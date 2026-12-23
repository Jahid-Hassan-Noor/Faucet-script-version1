const timerFromModel = document.getElementById("timer-from-model");
const timeLeft = document.getElementById("time-left");
const waitingText = document.getElementById("waiting_to_draw");
const timerValue = timerFromModel.textContent;

setInterval(() => {
  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);
  const timeLeftUnix = timerValue - curTime;

  if (timeLeftUnix > 0) {
    const timerD = Math.floor(timeLeftUnix / 86400);
    const timerH = Math.floor((timeLeftUnix / 3600) % 24);
    const timerM = Math.floor((timeLeftUnix / 60) % 60);
    const timerS = Math.floor( timeLeftUnix % 60);
    waitingText.style.display = "none";
    document.getElementById("days").innerHTML = timerD;
    document.getElementById("hours").innerHTML = timerH;
    document.getElementById("minutes").innerHTML = timerM;
    document.getElementById("seconds").innerHTML = timerS;
  } else {
    waitingText.style.display = "flex";
    document.getElementById("days").innerHTML = "0";
    document.getElementById("hours").innerHTML = "0";
    document.getElementById("minutes").innerHTML = "0";
    document.getElementById("seconds").innerHTML = "0";
  }

  if (window.history.replaceState) {
    window.history.replaceState(null, null, window.location.href);
  }
}, 1000);
