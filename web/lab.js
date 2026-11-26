"use strict";

const cleanScore = 0.95;
const patchedScore = 0.45;
const thresholdInput = document.querySelector("#threshold");
const thresholdOutput = document.querySelector("#threshold-value");
const observation = document.querySelector("#observation");
const animateButton = document.querySelector("#animate");
const presetButtons = document.querySelectorAll("[data-threshold]");
const motionPreference = window.matchMedia("(prefers-reduced-motion: reduce)");
let animationTimer = null;
let animationDirection = 1;

function updatePanel(panelName, score, threshold) {
  const retained = score >= threshold;
  const status = document.querySelector(`#${panelName}-status`);
  const comparison = document.querySelector(`#${panelName}-comparison`);
  const detectionBox = document.querySelector(`#${panelName}-box`);
  status.textContent = retained ? "保留检测框" : "过滤检测框";
  status.className = `result-badge ${retained ? "is-kept" : "is-filtered"}`;
  detectionBox.setAttribute("visibility", retained ? "visible" : "hidden");
  comparison.textContent = `${score.toFixed(2)} ${retained ? "≥" : "<"} ${threshold.toFixed(2)}，${retained ? "满足保留条件" : "低于保留门槛"}`;
  return retained;
}

function render() {
  const threshold = Number(thresholdInput.value);
  const cleanRetained = updatePanel("clean", cleanScore, threshold);
  const patchedRetained = updatePanel("patched", patchedScore, threshold);
  thresholdOutput.value = threshold.toFixed(2);
  thresholdInput.setAttribute("aria-valuetext", `${threshold.toFixed(2)}，两组使用同一阈值`);
  document.documentElement.style.setProperty("--threshold", `${threshold * 100}%`);
  presetButtons.forEach((button) => {
    button.setAttribute("aria-pressed", String(Number(button.dataset.threshold) === threshold));
  });

  if (cleanRetained && patchedRetained) {
    observation.textContent = "两个框都被保留。0.45 已达到当前门槛，补丁图中的飞机仍有检测框。";
  } else if (cleanRetained) {
    observation.textContent = "原图框保留，补丁图框被过滤。两组使用同一阈值。";
  } else {
    observation.textContent = "两个框都被过滤。门槛已高于原图的 0.95 分数，当前干净基线也发生漏检。";
  }
}

function stopAnimation() {
  window.clearInterval(animationTimer);
  animationTimer = null;
  animateButton.setAttribute("aria-pressed", "false");
  animateButton.textContent = "动态演示门槛变化 ↔";
  document.querySelector(".live-observation").setAttribute("aria-live", "polite");
}

function setThreshold(value) {
  stopAnimation();
  thresholdInput.value = Number(value).toFixed(2);
  render();
}

thresholdInput.addEventListener("input", () => {
  stopAnimation();
  render();
});

presetButtons.forEach((button) => {
  button.addEventListener("click", () => setThreshold(button.dataset.threshold));
});

document.querySelector("#reset").addEventListener("click", () => setThreshold(0.5));

animateButton.addEventListener("click", () => {
  if (animationTimer !== null) {
    stopAnimation();
    return;
  }

  animateButton.setAttribute("aria-pressed", "true");
  animateButton.textContent = "暂停动态演示 Ⅱ";
  document.querySelector(".live-observation").setAttribute("aria-live", "off");
  animationTimer = window.setInterval(() => {
    const nextValue = Number(thresholdInput.value) + animationDirection * 0.01;
    thresholdInput.value = Math.min(0.8, Math.max(0.2, nextValue)).toFixed(2);
    if (nextValue >= 0.8 || nextValue <= 0.2) {
      animationDirection *= -1;
    }
    render();
  }, 130);
});

function syncMotionPreference() {
  if (motionPreference.matches) {
    stopAnimation();
  }
  animateButton.disabled = motionPreference.matches;
  animateButton.title = motionPreference.matches ? "已遵循减少动态效果偏好，可手动调整阈值" : "在 0.20 与 0.80 之间往返改变阈值";
}

motionPreference.addEventListener("change", syncMotionPreference);
document.addEventListener("visibilitychange", () => {
  if (document.hidden) {
    stopAnimation();
  }
});

document.querySelector("#export").addEventListener("click", () => {
  const threshold = Number(thresholdInput.value);
  const rows = [
    ["record_type", "condition", "preset_score", "threshold", "rule", "retained"],
    ["teaching_demo", "clean", cleanScore.toFixed(2), threshold.toFixed(2), "score>=threshold", String(cleanScore >= threshold)],
    ["teaching_demo", "patched", patchedScore.toFixed(2), threshold.toFixed(2), "score>=threshold", String(patchedScore >= threshold)]
  ];
  const content = "\uFEFF" + rows.map((row) => row.join(",")).join("\r\n");
  const downloadUrl = URL.createObjectURL(new Blob([content], { type: "text/csv;charset=utf-8" }));
  const downloadLink = document.createElement("a");
  downloadLink.href = downloadUrl;
  downloadLink.download = `teaching-demo-threshold-${threshold.toFixed(2)}.csv`;
  document.body.append(downloadLink);
  downloadLink.click();
  downloadLink.remove();
  window.setTimeout(() => URL.revokeObjectURL(downloadUrl), 1000);
});

syncMotionPreference();
render();
