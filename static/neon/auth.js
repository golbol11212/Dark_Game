// Extracted from templates/accounts/auth.html
// - custom cursor
// - slider switch
// - sparks canvas

(function () {
  // 1) Cursor
  const dot = document.getElementById("cursor-dot");
  const outline = document.getElementById("cursor-outline");

  window.addEventListener("mousemove", (e) => {
    const posX = e.clientX;
    const posY = e.clientY;

    dot.style.left = `${posX}px`;
    dot.style.top = `${posY}px`;

    outline.style.left = `${posX}px`;
    outline.style.top = `${posY}px`;
  });

  const interactives = document.querySelectorAll("button, span, input, a");
  interactives.forEach((el) => {
    el.addEventListener("mouseenter", () => document.body.classList.add("cursor-hover"));
    el.addEventListener("mouseleave", () => document.body.classList.remove("cursor-hover"));
  });

  window.addEventListener("mousedown", () => document.body.classList.add("cursor-click"));
  window.addEventListener("mouseup", () => document.body.classList.remove("cursor-click"));

  // 2) Slider
  window.goTo = function goTo(target) {
    const slider = document.getElementById("slider");
    const loginP = document.getElementById("page-login");
    const regP = document.getElementById("page-register");

    if (target === "register") {
      slider.style.transform = "translateX(-50%)";
      loginP.classList.add("inactive");
      regP.classList.remove("inactive");
    } else {
      slider.style.transform = "translateX(0%)";
      regP.classList.add("inactive");
      loginP.classList.remove("inactive");
    }
  };

  // 3) Sparks
  const canvas = document.getElementById("sparks");
  const ctx = canvas.getContext("2d");
  const sparks = [];

  function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }
  window.addEventListener("resize", resize);
  resize();

  class Spark {
    constructor() {
      this.init();
    }
    init() {
      this.x = Math.random() * canvas.width;
      this.y = canvas.height + 10;
      this.speed = 0.4 + Math.random() * 1.2;
      this.size = Math.random() * 1.5;
      this.alpha = 1;
      this.color = Math.random() > 0.5 ? "#00f0ff" : "#bc13fe";
    }
    update() {
      this.y -= this.speed;
      this.alpha -= 0.003;
      if (this.alpha <= 0) this.init();
    }
    draw() {
      ctx.fillStyle = this.color;
      ctx.globalAlpha = this.alpha;
      ctx.fillRect(this.x, this.y, this.size, this.size);
    }
  }

  for (let i = 0; i < 50; i++) sparks.push(new Spark());

  function animate() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    sparks.forEach((s) => {
      s.update();
      s.draw();
    });
    requestAnimationFrame(animate);
  }
  animate();
})();
