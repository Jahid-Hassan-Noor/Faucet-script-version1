const currentTime = document.querySelectorAll(".current-time");
const buttonText = document.querySelectorAll(".button__text");
const claimButton = document.querySelectorAll(".claim__button");
const ptcWait = document.getElementById("ptc-wait");

// const claimButtonStyleChange = document.querySelector(".claim__button");

setInterval(() => {
  const ptcWaitUnix = Math.floor(ptcWait.textContent);

  const now = new Date().getTime();
  const curTime = Math.floor(now / 1000);
  currentTime.forEach(curElement => {
    curElement.value = curTime;
  });

  const diff = ptcWaitUnix - curTime;
  
  const m = Math.floor((ptcWaitUnix / 60 - curTime / 60) % 60);
  const s = Math.floor((ptcWaitUnix - curTime) % 60);

  if (diff > 0) {
    buttonText.forEach(btnText => {
      btnText.innerHTML = m + " : " + s;
    });
    claimButton.forEach(claimBtn => {
      claimBtn.disabled = true;
      // claimButton.disabled = false ;
    });
    
  } else if (diff == 0) {
    window.location.reload();
  } else {
    claimButton.forEach(claimBtN => {
      // claimButton.disabled = false;
      claimBtN.disabled = false;
      claimBtN.style.cursor = "pointer"
    });
    
    // claimButtonStyleChange.style.cursor = "pointer";
  }

}, 1000);
