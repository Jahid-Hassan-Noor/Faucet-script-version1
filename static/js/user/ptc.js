const currentTime = document.querySelectorAll(".current-time");

setInterval(() => {

    const now = new Date().getTime();
    const curTime = Math.floor(now / 1000);

    currentTime.forEach(curElement => {
      curElement.value = curTime;
    });

    console.log(curTime)
    console.log(curTime)
  }, 1000);