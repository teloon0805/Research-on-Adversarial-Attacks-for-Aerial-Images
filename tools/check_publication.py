import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys


ROOT_FILES = {'.gitignore', '.gitattributes', 'AGENTS.md', 'README.md'}
SPECIAL_FILES = {
    '.githooks/pre-commit',
    '.githooks/pre-push',
    'tools/check_publication.py',
}
PUBLIC_EXTENSIONS = {
    'docs': {'.md', '.json', '.svg', '.png', '.jpg', '.jpeg', '.webp'},
    'references': {'.md', '.bib'},
    'experiments': {'.md', '.json', '.csv'},
    'web': {'.html', '.css', '.js'},
}
WINDOW_SIZE = 8


def git_output(repository, *arguments):
    command = ['git', '-C', str(repository), '-c',
               'core.excludesFile=' + str(repository / '.gitignore'), *arguments]
    return subprocess.check_output(command, stderr=subprocess.PIPE)


def normalized_lines(content):
    if b'\x00' in content:
        return []
    return [line.strip() for line in content.decode('utf-8', errors='replace').splitlines()
            if line.strip()]


def fragment_hashes(lines):
    for offset in range(len(lines) - WINDOW_SIZE + 1):
        fragment = '\n'.join(lines[offset:offset + WINDOW_SIZE]).encode('utf-8')
        if len(fragment) >= 120:
            yield hashlib.sha256(fragment).digest()


def private_fingerprints(source):
    fingerprints = set()
    source_count = 0
    if not source.is_dir():
        return fingerprints, source_count
    for filename in source.rglob('*'):
        if filename.is_file() and filename.suffix.lower() == '.py':
            lines = normalized_lines(filename.read_bytes())
            fingerprints.update(fragment_hashes(lines))
            source_count += 1
    return fingerprints, source_count


def public_path_allowed(filename):
    if filename in ROOT_FILES or filename in SPECIAL_FILES:
        return True
    path = PurePosixPath(filename)
    for component in path.parts[:-1]:
        normalized = component.lower().replace('-', '').replace('_', '')
        if normalized.startswith('appa') or normalized in {'private', 'restricted'}:
            return False
    return path.suffix.lower() in PUBLIC_EXTENSIONS.get(path.parts[0], set())


def staged_entries(repository):
    entries = set()
    for record in git_output(repository, 'ls-files', '--stage', '-z').split(b'\x00'):
        if not record:
            continue
        metadata, filename = record.split(b'\t', 1)
        mode, object_id, stage = metadata.decode('ascii').split()
        if stage != '0':
            raise ValueError('Resolve index conflicts before publication checks.')
        entries.add((object_id, filename.decode('utf-8'), mode))
    return entries


def history_entries(repository, references):
    entries = set()
    commits = git_output(repository, 'rev-list', '--end-of-options', *references, '--').splitlines()
    for commit in commits:
        records = git_output(repository, 'ls-tree', '-r', '-z', commit.decode('ascii'))
        for record in records.split(b'\x00'):
            if not record:
                continue
            metadata, filename = record.split(b'\t', 1)
            mode, object_type, object_id = metadata.decode('ascii').split()
            if object_type != 'blob':
                raise ValueError('Submodules require a separate publication review.')
            entries.add((object_id, filename.decode('utf-8'), mode))
    return entries, len(commits)


def push_references():
    references = set()
    for line in sys.stdin:
        fields = line.split()
        if len(fields) != 4:
            raise ValueError('Unexpected pre-push input.')
        object_id = fields[1]
        if object_id.strip('0'):
            references.add(object_id)
    return sorted(references)


def main():
    parser = argparse.ArgumentParser(description='Check public material against the AP-PA source restriction.')
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--staged', action='store_true')
    modes.add_argument('--history', nargs='+', metavar='REF')
    modes.add_argument('--push', action='store_true')
    parser.add_argument('--private-source', type=Path)
    arguments = parser.parse_args()
    repository = Path(subprocess.check_output(
        ['git', 'rev-parse', '--show-toplevel'], stderr=subprocess.PIPE
    ).decode('utf-8').strip())
    configured_source = os.environ.get('APPA_PRIVATE_SOURCE')
    source = arguments.private_source or (Path(configured_source) if configured_source
                                          else repository.parent / 'AP-PA-main')
    fingerprints, source_count = private_fingerprints(source)
    if not fingerprints:
        raise ValueError('Protected source fingerprints unavailable; configure APPA_PRIVATE_SOURCE before publishing.')
    commit_count = 0
    if arguments.staged:
        entries = staged_entries(repository)
    else:
        references = push_references() if arguments.push else arguments.history
        if not references:
            print('Publication check passed: no new refs to push.')
            return 0
        entries, commit_count = history_entries(repository, references)

    violations = set()
    content_cache = {}
    for object_id, filename, mode in sorted(entries):
        if mode not in {'100644', '100755'} or not public_path_allowed(filename):
            violations.add((filename, 'path or file type outside the public-material policy'))
            continue
        if object_id not in content_cache:
            content = git_output(repository, 'cat-file', 'blob', object_id)
            content_cache[object_id] = bool(fingerprints.intersection(
                fragment_hashes(normalized_lines(content))))
        if content_cache[object_id]:
            violations.add((filename, 'matches a protected source fragment'))

    print(json.dumps({
        'result': 'blocked' if violations else 'passed',
        'checked_file_versions': len(entries),
        'checked_commits': commit_count,
        'private_source_files': source_count,
        'source_fingerprints_available': bool(fingerprints),
        'violations': [{'path': path, 'reason': reason} for path, reason in sorted(violations)],
    }, ensure_ascii=True))
    return 1 if violations else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print('Publication check failed: ' + str(error), file=sys.stderr)
        sys.exit(2)
