document.addEventListener("DOMContentLoaded", function () {

  /*------------------ SLIDER CODE -----------------*/

  let index = 0;
  let imgs = document.querySelectorAll(".slider img");
  let dotsBox = document.getElementById("dots");
  let captionBox = document.getElementById("caption");

  if (dotsBox && imgs.length > 0 && captionBox) {

    captionBox.innerText = imgs[0].dataset.text || "";

    imgs.forEach((img, i) => {

      let dot = document.createElement("span");
      dot.classList.add("dot");

      if (i === 0) {
        dot.classList.add("active");
        img.classList.add("active");
      }

      dot.addEventListener("click", function () {
        go(i);
      });

      dotsBox.appendChild(dot);
    });

    let dots = document.querySelectorAll(".dot");

    function show(i) {

      if (!imgs[i] || !dots[i]) return;

      imgs.forEach(function(img){
        img.classList.remove("active");
      });

      dots.forEach(function(dot){
        dot.classList.remove("active");
      });

      imgs[i].classList.add("active");
      dots[i].classList.add("active");

      captionBox.innerText = imgs[i].dataset.text || "";
    }

    function change(n) {

      index += n;

      if (index >= imgs.length) {
        index = 0;
      }

      if (index < 0) {
        index = imgs.length - 1;
      }

      show(index);
    }

    function go(n) {
      index = n;
      show(index);
    }

    window.change = change;
    window.go = go;

    setInterval(function(){
      change(1);
    },3000);

  }


  /*--------------- APPOINTMENT AUTO UPDATE ------------*/

  let cards = document.querySelectorAll(".tracking-card");

  if (cards.length > 0) {

    setInterval(function(){

      cards.forEach(function(card){

        let apptId = card.getAttribute("data-id");
        let oldStatus = card.getAttribute("data-status");

        fetch("/check_status/" + apptId)

        .then(function(response){
          if (!response.ok){
            throw new Error("Server error");
          }
          return response.json();
        })

        .then(function(data){

          if (oldStatus !== data.status){
            location.reload();
          }

        })

        .catch(function(error){
          console.error("Status check error:", error);
        });

      });

    },3000);

  }


  /*------- DOCTOR DASHBOARD AUTO REFRESH ------*/

  let doctorTable = document.querySelector(".doctor-table");

  if (doctorTable) {

    setInterval(function(){
      location.reload();
    },5000);

  }

});
