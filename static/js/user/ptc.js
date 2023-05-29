const currentTime = document.querySelectorAll(".current-time");

setInterval(() => {

    const now = new Date().getTime();
    const curTime = Math.floor(now / 1000);
    currentTime.value = curTime;
  
  }, 1000);