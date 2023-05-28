const timerFromModel = document.getElementById("timer-from-model");
const autofaucetTimer = document.getElementById("autofaucet-timer");
const currentTime = document.getElementById("current-time");
const claimButton = document.getElementById("claim-button");
const claimButtonDiv = document.getElementById("claim-button-div");
const claimButtonStyleChange = document.querySelector(".claim__button");

const timerValue = timerFromModel.textContent;
const timerM = Math.floor((timerValue / 60) % 60);
const timerS = Math.floor(timerValue % 60);
autofaucetTimer.innerHTML = timerM + " : " + timerS;

console.log(timerValue);

let progressBar = document.querySelector(".circular-progress");
let valueContainer = document.querySelector(".value-container");

let progressValue = 0;
let progressEndValue = 100;
let speed = timerValue * 10;

let progress = setInterval(() => {
  progressValue++;
  valueContainer.textContent = `${progressValue}%`;
  progressBar.style.background = `conic-gradient(
      #4d5bf9 ${progressValue * 3.6}deg,
      #aec7fa ${progressValue * 3.6}deg
  )`;


  if (progressValue == progressEndValue) {
    clearInterval(progress);
    // claimButton.disabled = true;
    claimButton.disabled = false;
    claimButtonStyleChange.style.cursor = "pointer";
    claimButtonDiv.style.display = "flex";
  } else {
    claimButton.disabled = true;
    // claimButton.disabled = false ;
    claimButtonDiv.style.display = "none";
  }
}, speed);

if (window.history.replaceState) {
  window.history.replaceState(null, null, window.location.href);
}

setInterval(() => {

  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);
  currentTime.value = curTime;


}, 1000);