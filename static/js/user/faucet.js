const faucetWait = document.getElementById('faucet-wait')
const currentTime = document.getElementById('current-time')
const buttonText = document.getElementById('button-text')
const claimButton = document.getElementById('claim-button')
// const claimButtonStyleChange = document.getElementById('claim-buttton')

console.log(buttonText.textContent)
console.log(faucetWait.textContent)




setInterval(()=>{
  const faucetWaitUnix = Math.floor(faucetWait.textContent)
  
  const now = new Date().getTime()
  const curTime = Math.floor(now / 1000);

  const diff = faucetWaitUnix - curTime

  // const d = faucetWait / (1000 * 60 * 60 * 24) - ( now / ( 1000 * 60 * 60 * 24 ))
  // const h = faucetWait / (1000 * 60 * 60 * 24) - ( now / ( 1000 * 60 * 60 * 24 ))
  const m = Math.floor((faucetWaitUnix / 60  - ( curTime / 60 )) % 60) 
  const s = Math.floor((faucetWaitUnix  -  curTime ) % 60)
  currentTime.value = curTime;

  if (diff>0) {
    claimButton.disabled = true ;
    buttonText.innerHTML = m + " : " + s ;
    

  } else{
    claimButton.disabled = false ;
    console.log(curTime)
    console.log(diff)
  }


  
}, 1000)






























// const countDown = setInterval(() => {
//   if (typeof wait !== 'undefined') {
//     if (wait == 0) {
//       clearInterval(countDown);
//       location.href = "";
//     }
//     let minutes = Math.floor(wait / 60);
//     let seconds = wait % 60;
//     $("#minute").text(minutes);
//     $("#second").text(seconds);
//     wait -= 1;
//   }
// }, 1000);

// $(document).ready(function () {
//   let timer = 6;
//   const counter = setInterval(() => {
//     if (timer == 0) {
//       $(".claim-button").html(
//         '<i class="far fa-check-circle"></i> Collect your reward'
//       );
//       $(".claim-button").removeAttr("disabled");
//       clearInterval(counter);
//     } else {
//       if (timer === 1) {
//         $(".claim-button").text(`Please wait ${timer} second`);
//       } else {
//         $(".claim-button").text(`Please wait ${timer} seconds`);
//       }
//       --timer;
//     }
//   }, 1000);
// });
