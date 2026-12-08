// The only JavaScript: reading aloud uses the browser's voice.
document.querySelectorAll("[data-say]").forEach((button) => {
  button.onclick = () => {
    speechSynthesis.cancel();
    const voice = new SpeechSynthesisUtterance(button.dataset.say);
    voice.lang = "fr-FR";
    voice.rate = 0.85;
    speechSynthesis.speak(voice);
  };
});
