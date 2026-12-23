// const currentTime = document.querySelectorAll(".current-time");

// const faucetWait = document.getElementById("faucet-wait");
// const buttonText = document.getElementById("button-text");
// const claimButton = document.getElementById("claim-button");
// const claimButtonStyleChange = document.querySelector(".claim__button");


// setInterval(() => {
  
  //     const now = new Date().getTime();
  //     const curTime = Math.floor(now / 1000);
  //     currentTime.value = curTime;
  
  //   }, 1000);
  
  

  
  
  
  
const timerFromModel = document.getElementById("timer-from-model");
const shortlinkTimeout = document.getElementById("shortlink-timeout");
const currentTime = document.querySelectorAll(".current-time");
const buttonText = document.querySelectorAll(".button__text");
const claimButton = document.querySelectorAll(".claim__button");
// const shortlinkWait = document.getElementById("shortlink-wait");

// const claimButtonStyleChange = document.querySelector(".claim__button");
const timerValue = timerFromModel.textContent;
const timerM = Math.floor((timerValue / 60) % 60);
const timerS = Math.floor(timerValue % 60);
shortlinkTimeout.innerHTML = timerM + " : " + timerS;


// setInterval(() => {
//   const shortlinkWaitUnix = Math.floor(shortlinkWait.textContent);

//   const now = new Date().getTime();
//   const curTime = Math.floor(now / 1000);
//   currentTime.forEach(curElement => {
//     curElement.value = curTime;
//   });

//   const diff = shortlinkWaitUnix - curTime;
  
//   const m = Math.floor((shortlinkWaitUnix / 60 - curTime / 60) % 60);
//   const s = Math.floor((shortlinkWaitUnix - curTime) % 60);

//   if (diff > 0) {
//     buttonText.forEach(btnText => {
//       btnText.innerHTML = m + " : " + s;
//     });
//     claimButton.forEach(claimBtn => {
//       claimBtn.disabled = true;
//       // claimButton.disabled = false ;
//     });
    
//   } else if (diff == 0) {
//     window.location.reload();
//   } else {
//     claimButton.forEach(claimBtN => {
//       // claimButton.disabled = false;
//       claimBtN.disabled = false;
//       claimBtN.style.cursor = "pointer"
//     });
    
//     // claimButtonStyleChange.style.cursor = "pointer";
//   }

// }, 1000);