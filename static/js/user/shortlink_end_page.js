// const ptcWait = document.getElementById("ptc-wait");
// const ptcTimer = document.getElementById("ptc-timer");
const currentTime = document.getElementById("current-time");
const claimButton = document.getElementById("claim-button");
// const homeButton = document.getElementById("go-dashboard");

// homeButton.style.display = "none";
const timeNow = new Date().getTime();
const timeNowSeconds = Math.floor(timeNow / 1000);

const shortlinkWaitUnix = timeNowSeconds + 5;

setInterval(() => {
  
  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);
  

  const diff = shortlinkWaitUnix - curTime;

  const m = Math.floor((shortlinkWaitUnix / 60 - curTime / 60) % 60);
  const s = Math.floor((shortlinkWaitUnix - curTime) % 60);
  currentTime.value = curTime;

  if (diff > 0) {
    claimButton.disabled = true;
    // claimButton.disabled = false ;
    claimButton.innerHTML = m + " : " + s;
  } else if (diff == 0) {
    claimButton.innerHTML = "Collect";
  } else {
    claimButton.disabled = false;
    claimButton.style.cursor = "pointer";
  }
}, 1000);

$('#go-dashboard').hide();



