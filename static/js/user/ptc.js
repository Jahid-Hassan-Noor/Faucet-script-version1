const buttonText = document.querySelectorAll(".button__text");
const claimButton = document.querySelectorAll(".claim__button");
const ptcWait = document.getElementById("ptc-wait");

let ptcWaitInt = parseInt(ptcWait.textContent);
if (ptcWaitInt > 0){
  let progress = setInterval(() => {
    ptcWaitInt--;
    
    const m = Math.floor((ptcWaitInt / 60 ) % 60);
    const s = Math.floor(ptcWaitInt % 60);

    if (ptcWaitInt > 0) {
      buttonText.forEach(btnText => {
        btnText.innerHTML = m + "m : " + s + "s";
      });
      claimButton.forEach(claimBtn => {
        claimBtn.disabled = true;
      });
    } else {
      clearInterval(progress);
      window.location.reload();
      claimButton.forEach(claimBtN => {
        claimBtN.disabled = false;
        claimBtN.style.cursor = "pointer"
      });
    }
  }, 1000);
}