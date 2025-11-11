// Grand TAJ Hotel - Simple UI Enhancements

document.addEventListener("DOMContentLoaded", () => {
  console.log("🏨 Grand TAJ Hotel Website Loaded Successfully!");

  // Fade in animations for sections
  const fadeElements = document.querySelectorAll('.fade-in');
  fadeElements.forEach((el, i) => {
    setTimeout(() => el.classList.add('show'), i * 200);
  });
});
