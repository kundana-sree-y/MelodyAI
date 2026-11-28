
document.addEventListener("DOMContentLoaded", () => {

    let selectedMood = "Relaxed";
    let selectedGenre = "Ambient";

    const moodCards = document.querySelectorAll(".mood-card");
    const genreCards = document.querySelectorAll(".genre-card");

    const bpmSlider = document.getElementById("bpm");
    const bpmValue = document.getElementById("bpmValue");

    const durationSlider = document.getElementById("duration");
    const durationValue = document.getElementById("durationValue");

    const generateBtn = document.getElementById("generateBtn");
    const generateText = document.getElementById("generateText");

    const loadingMessage = document.getElementById("loadingMessage");
    const resultCard = document.getElementById("resultCard");

    const audioPlayer = document.getElementById("audioPlayer");
    const downloadBtn = document.getElementById("downloadBtn");

    const trackTitle = document.getElementById("trackTitle");
    const trackSubtitle = document.getElementById("trackSubtitle");
    const trackMood = document.getElementById("trackMood");
    const trackGenre = document.getElementById("trackGenre");
    const trackBpm = document.getElementById("trackBpm");

    const generationDetails = document.getElementById("generationDetails");
    const regenerateBtn = document.getElementById("regenerateBtn");

    moodCards.forEach(card => {
        card.addEventListener("click", () => {
            moodCards.forEach(item => item.classList.remove("selected"));
            card.classList.add("selected");
            selectedMood = card.dataset.mood;
        });
    });

    genreCards.forEach(card => {
        card.addEventListener("click", () => {
            genreCards.forEach(item => item.classList.remove("selected"));
            card.classList.add("selected");
            selectedGenre = card.dataset.genre;
        });
    });

    bpmSlider.addEventListener("input", () => {
        bpmValue.textContent = bpmSlider.value;
    });

    durationSlider.addEventListener("input", () => {
        durationValue.textContent = durationSlider.value;
    });

    async function generateMusic() {

        const bpm = Number(bpmSlider.value);
        const duration = Number(durationSlider.value);

        generateBtn.disabled = true;
        generateText.textContent = "Generating...";
        loadingMessage.classList.remove("hidden");
        resultCard.classList.add("hidden");

        try {

            const response = await fetch("/generate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    mood: selectedMood,
                    genre: selectedGenre,
                    bpm: bpm,
                    duration: duration
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Music generation failed.");
            }

            trackTitle.textContent = `${selectedMood} ${selectedGenre} Melody`;
            trackSubtitle.textContent = "Original procedural composition";
            trackMood.textContent = selectedMood;
            trackGenre.textContent = selectedGenre;
            trackBpm.textContent = `${bpm} BPM`;

            // Refresh the audio source to avoid browser caching
            audioPlayer.pause();
            audioPlayer.removeAttribute("src");
            audioPlayer.load();

            audioPlayer.src = data.audio_url + "?v=" + Date.now();
            audioPlayer.load();

            downloadBtn.href = data.audio_url;
            downloadBtn.download = `MelodyAI_${selectedMood}_${selectedGenre}.wav`;

            generationDetails.textContent =
                `${data.notes_generated} musical notes generated · ` +
                `${data.duration} seconds · ${data.bpm} BPM`;

            resultCard.classList.remove("hidden");

            resultCard.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

            // Attempt to play the generated track
            try {
                await audioPlayer.play();
            } catch (playError) {
                console.log("Automatic playback blocked. Use the player Play button.");
            }

        } catch (error) {

            alert(error.message || "Something went wrong.");

        } finally {

            generateBtn.disabled = false;
            generateText.textContent = "Generate My Music";
            loadingMessage.classList.add("hidden");

        }
    }

    generateBtn.addEventListener("click", generateMusic);
    regenerateBtn.addEventListener("click", generateMusic);

});
