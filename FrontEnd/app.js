
// ========================================
// JARVIS - HYBRID HOLOGRAPHIC EARTH
// ========================================

const clock = document.getElementById("clock");
const button = document.getElementById("activate");
const message = document.getElementById("message");
const state = document.getElementById("state");

const container = document.getElementById("three-container");

// CLOCK
function updateClock() {
    clock.textContent = new Date().toLocaleTimeString();
}

setInterval(updateClock, 1000);
updateClock();

// ========================================
// THREE.JS SCENE
// ========================================

const scene = new THREE.Scene();

const camera = new THREE.PerspectiveCamera(
    45,
    container.clientWidth / container.clientHeight,
    0.1,
    100
);

camera.position.set(0, 0, 5.5);

const renderer = new THREE.WebGLRenderer({
    alpha: true,
    antialias: true
});

renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));

renderer.setSize(
    container.clientWidth,
    container.clientHeight
);

container.appendChild(renderer.domElement);

// ========================================
// EARTH GROUP
// ========================================

const earthGroup = new THREE.Group();
scene.add(earthGroup);

// Earth geometry
const earthGeometry = new THREE.SphereGeometry(
    1.25,
    48,
    48
);

// Earth texture
const textureLoader = new THREE.TextureLoader();

const earthTexture = textureLoader.load(
    "https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg",
    () => {
        console.log("JARVIS: Earth texture loaded");
    },
    undefined,
    () => {
        console.warn("JARVIS: Earth texture failed to load");
    }
);

const earthMaterial = new THREE.MeshPhongMaterial({
    map: earthTexture,
    shininess: 15
});

const earth = new THREE.Mesh(
    earthGeometry,
    earthMaterial
);

earthGroup.add(earth);

// ========================================
// TECHNICAL WIREFRAME
// ========================================

const gridGeometry = new THREE.SphereGeometry(
    1.265,
    24,
    16
);

const gridMaterial = new THREE.MeshBasicMaterial({
    color: 0x00dfff,
    wireframe: true,
    transparent: true,
    opacity: 0.16
});

const earthGrid = new THREE.Mesh(
    gridGeometry,
    gridMaterial
);

earthGroup.add(earthGrid);

// ========================================
// ATMOSPHERE
// ========================================

const atmosphereGeometry = new THREE.SphereGeometry(
    1.34,
    32,
    32
);

const atmosphereMaterial = new THREE.MeshBasicMaterial({
    color: 0x008cff,
    transparent: true,
    opacity: 0.09,
    side: THREE.BackSide
});

const atmosphere = new THREE.Mesh(
    atmosphereGeometry,
    atmosphereMaterial
);

earthGroup.add(atmosphere);

// ========================================
// LIGHTING
// ========================================

const ambientLight = new THREE.AmbientLight(
    0xffffff,
    1.5
);

scene.add(ambientLight);

const directionalLight = new THREE.DirectionalLight(
    0xffffff,
    2
);

directionalLight.position.set(4, 2, 5);
scene.add(directionalLight);

// ========================================
// ORBITAL RINGS
// ========================================

const orbitMaterial = new THREE.MeshBasicMaterial({
    color: 0x00cfff,
    transparent: true,
    opacity: 0.65
});

function createOrbit(radius, tube, rotationX, rotationY) {

    const geometry = new THREE.TorusGeometry(
        radius,
        tube,
        8,
        120
    );

    const orbit = new THREE.Mesh(
        geometry,
        orbitMaterial
    );

    orbit.rotation.x = rotationX;
    orbit.rotation.y = rotationY;

    earthGroup.add(orbit);

    return orbit;
}

const orbitOne = createOrbit(1.65, 0.009, 1.1, 0.2);
const orbitTwo = createOrbit(1.85, 0.006, 0.5, 1.0);
const orbitThree = createOrbit(2.0, 0.005, 1.4, 0.8);

// ========================================
// ORBITAL MARKERS
// ========================================

function createMarker() {

    const geometry = new THREE.SphereGeometry(
        0.045,
        12,
        12
    );

    const material = new THREE.MeshBasicMaterial({
        color: 0x8af5ff
    });

    return new THREE.Mesh(geometry, material);
}

const markerOne = createMarker();
const markerTwo = createMarker();

earthGroup.add(markerOne);
earthGroup.add(markerTwo);

markerOne.position.set(1.65, 0, 0);
markerTwo.position.set(-1.85, 0, 0);

// ========================================
// BACKGROUND STARS
// ========================================

const starGeometry = new THREE.BufferGeometry();

const starPositions = [];

for (let i = 0; i < 500; i++) {

    starPositions.push(
        (Math.random() - 0.5) * 20,
        (Math.random() - 0.5) * 20,
        (Math.random() - 0.5) * 10 - 3
    );

}

starGeometry.setAttribute(
    "position",
    new THREE.Float32BufferAttribute(starPositions, 3)
);

const starMaterial = new THREE.PointsMaterial({
    color: 0x65dfff,
    size: 0.018
});

const stars = new THREE.Points(
    starGeometry,
    starMaterial
);

scene.add(stars);

// ========================================
// MOUSE INTERACTION
// ========================================

let dragging = false;
let previousX = 0;
let previousY = 0;

renderer.domElement.addEventListener("pointerdown", (event) => {

    dragging = true;

    previousX = event.clientX;
    previousY = event.clientY;

    renderer.domElement.setPointerCapture(event.pointerId);

});

renderer.domElement.addEventListener("pointermove", (event) => {

    if (!dragging) return;

    const deltaX = event.clientX - previousX;
    const deltaY = event.clientY - previousY;

    earthGroup.rotation.y += deltaX * 0.005;
    earthGroup.rotation.x += deltaY * 0.005;

    previousX = event.clientX;
    previousY = event.clientY;

});

renderer.domElement.addEventListener("pointerup", () => {
    dragging = false;
});

renderer.domElement.addEventListener("pointercancel", () => {
    dragging = false;
});

// Zoom with mouse wheel
renderer.domElement.addEventListener("wheel", (event) => {

    camera.position.z += event.deltaY * 0.003;

    camera.position.z = THREE.MathUtils.clamp(
        camera.position.z,
        3.5,
        8
    );

});

// ========================================
// ANIMATION
// ========================================

function animate() {

    requestAnimationFrame(animate);

    if (!dragging) {
        earth.rotation.y += 0.0015;
    }

    orbitOne.rotation.z += 0.001;
    orbitTwo.rotation.z -= 0.0015;
    orbitThree.rotation.z += 0.0008;

    stars.rotation.y += 0.0001;

    renderer.render(scene, camera);

}

animate();

// ========================================
// RESPONSIVE RESIZE
// ========================================

window.addEventListener("resize", () => {

    const width = container.clientWidth;
    const height = container.clientHeight;

    camera.aspect = width / height;
    camera.updateProjectionMatrix();

    renderer.setSize(width, height);

});

// ========================================
// JARVIS INITIALIZATION
// ========================================

let initialized = false;

button.addEventListener("click", () => {

    initialized = !initialized;

    if (initialized) {

        state.textContent = "JARVIS INITIALIZED";
        message.textContent = "GOOD DAY. SYSTEMS ARE READY.";
        button.textContent = "DEACTIVATE JARVIS";

    } else {

        state.textContent = "AWAITING COMMAND";

        message.textContent =
            "JUST A RATHER VERY INTELLIGENT SYSTEM";

        button.textContent = "INITIALIZE JARVIS";

    }

});

// ========================================
// JARVIS LIVE SYSTEM MONITOR
// ========================================

const cpuValue = document.getElementById("cpu-value");
const ramValue = document.getElementById("ram-value");
const backendStatus = document.getElementById("backend-status");

const cpuBar = document.getElementById("cpu-bar");
const ramBar = document.getElementById("ram-bar");

function updateBar(bar, value) {

    const percentage = Math.max(0, Math.min(100, value));

    bar.style.width = percentage + "%";

    bar.classList.remove("warning", "critical");

    if (percentage >= 90) {
        bar.classList.add("critical");
    } else if (percentage >= 75) {
        bar.classList.add("warning");
    }
}

async function updateSystemMonitor() {

    try {

        const response = await fetch("/api/system");

        if (!response.ok) {
            throw new Error("System API unavailable");
        }

        const data = await response.json();

        cpuValue.textContent = data.cpu_percent + "%";

        ramValue.textContent =
            data.ram_used_gb + " / " +
            data.ram_total_gb + " GB (" +
            data.ram_percent + "%)";

        updateBar(cpuBar, data.cpu_percent);
        updateBar(ramBar, data.ram_percent);

        backendStatus.textContent = "ONLINE";

    } catch (error) {

        cpuValue.textContent = "UNAVAILABLE";
        ramValue.textContent = "UNAVAILABLE";

        cpuBar.style.width = "0%";
        ramBar.style.width = "0%";

        backendStatus.textContent = "OFFLINE";

        console.error("JARVIS monitor:", error);

    }
}

updateSystemMonitor();
setInterval(updateSystemMonitor, 2000);

// ========================================
// JARVIS VOICE RECOGNITION
// ========================================


// ========================================
// JARVIS VOICE + COMMAND SYSTEM
// ========================================


// ========================================
// JARVIS VOICE + COMMAND SYSTEM
// ========================================

const voiceButton = document.getElementById("voice-button");
const voiceStatus = document.getElementById("voice-status");
const voiceResult = document.getElementById("voice-result");

const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

let recognition = null;
let isListening = false;
let shouldListen = false;
let isProcessing = false;

function jarvisSpeak(message) {
    voiceResult.textContent = message;

    const speech = new SpeechSynthesisUtterance(message);
    speech.lang = "en-IN";
    speech.rate = 1;
    speech.pitch = 0.9;

    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(speech);
}

async function getSystemStatus() {
    try {
        const response = await fetch("/api/system");
        if (!response.ok) throw new Error("API unavailable");

        const data = await response.json();

        jarvisSpeak(
            `Processor usage is ${data.cpu_percent} percent. ` +
            `Memory usage is ${data.ram_percent} percent.`
        );
    } catch (error) {
        jarvisSpeak("I cannot access the system monitor right now.");
    }
}

async function processJarvisCommand(command) {
    const text = command.toLowerCase().trim();

    console.log("JARVIS voice command:", text);

    if (text.includes("stop listening")) {
        shouldListen = false;
        if (recognition && isListening) recognition.stop();

        jarvisSpeak("Voice recognition stopped.");
        voiceStatus.textContent = "VOICE SYSTEM: STANDBY";
        return;
    }

    isProcessing = true;
    voiceStatus.textContent = "PROCESSING COMMAND...";

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: command
            })
        });

        if (!response.ok) {
            throw new Error("Python backend unavailable");
        }

        const data = await response.json();
        jarvisSpeak(data.reply);

        voiceStatus.textContent = "VOICE SYSTEM: ONLINE";

    } catch (error) {
        console.error("JARVIS voice error:", error);

        jarvisSpeak(
            "I cannot connect to my command system right now."
        );

        voiceStatus.textContent = "VOICE SYSTEM: CONNECTION ERROR";

    } finally {
        isProcessing = false;
    }
}

function startListening() {
    if (!recognition || !shouldListen || isListening || isProcessing) {
        return;
    }

    try {
        recognition.start();
        voiceStatus.textContent = "LISTENING...";
        voiceResult.textContent = "Speak now...";
    } catch (error) {
        console.log("Recognition start:", error);
    }
}

if (!SpeechRecognition) {
    voiceStatus.textContent = "VOICE SYSTEM: NOT SUPPORTED";
    voiceButton.disabled = true;

} else {
    recognition = new SpeechRecognition();

    recognition.lang = "en-IN";
    recognition.continuous = true;
    recognition.interimResults = false;

    recognition.onstart = () => {
        isListening = true;
        voiceStatus.textContent = "LISTENING...";
    };

    recognition.onresult = async (event) => {
        const lastResult = event.results[event.results.length - 1];

        if (!lastResult.isFinal || isProcessing) return;

        const transcript = lastResult[0].transcript.trim();

        if (!transcript) return;

        voiceResult.textContent = transcript;

        await processJarvisCommand(transcript);

        if (shouldListen) {
            voiceStatus.textContent = "VOICE SYSTEM: ONLINE";
        }
    };

    recognition.onerror = (event) => {
        console.error("Voice recognition error:", event.error);
        voiceStatus.textContent = "VOICE ERROR: " + event.error;

        if (event.error === "not-allowed" ||
            event.error === "service-not-allowed") {
            shouldListen = false;
        }
    };

    recognition.onend = () => {
        isListening = false;

        if (shouldListen && !isProcessing) {
            setTimeout(startListening, 1000);
        } else if (!shouldListen) {
            voiceStatus.textContent = "VOICE SYSTEM: STANDBY";
        }
    };

    // Manual button remains available as a fallback.
    voiceButton.addEventListener("click", () => {
        if (shouldListen) {
            shouldListen = false;
            recognition.stop();
            voiceStatus.textContent = "VOICE SYSTEM: STANDBY";
        } else {
            shouldListen = true;
            startListening();
        }
    });

    // Attempt automatic listening when JARVIS loads.
    window.addEventListener("load", () => {
        shouldListen = true;

        setTimeout(() => {
            startListening();
        }, 2000);
    });
}


// ========================================
// JARVIS TEXT CHAT SYSTEM
// ========================================

const chatInput = document.getElementById("chat-input");
const chatSend = document.getElementById("chat-send");
const chatMessages = document.getElementById("chat-messages");
const chatStatus = document.getElementById("chat-status");

function addChatMessage(text, sender) {

    const messageElement = document.createElement("div");

    messageElement.className =
        sender === "user" ? "user-message" : "jarvis-message";

    messageElement.textContent =
        (sender === "user" ? "YOU: " : "JARVIS: ") + text;

    chatMessages.appendChild(messageElement);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendChatMessage() {

    const userMessage = chatInput.value.trim();

    if (!userMessage) return;

    addChatMessage(userMessage, "user");

    chatInput.value = "";
    chatSend.disabled = true;
    chatStatus.textContent = "JARVIS: PROCESSING...";

    try {

        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: userMessage
            })
        });

        if (!response.ok) {
            throw new Error("Chat API unavailable");
        }

        const data = await response.json();

        addChatMessage(data.reply, "jarvis");

        chatStatus.textContent = "CHAT SYSTEM: ONLINE";

        jarvisSpeak(data.reply);

    } catch (error) {

        addChatMessage(
            "I cannot connect to my Python backend.",
            "jarvis"
        );

        chatStatus.textContent = "CHAT SYSTEM: CONNECTION ERROR";

        console.error("JARVIS chat error:", error);

    } finally {

        chatSend.disabled = false;
        chatInput.focus();

    }
}

chatSend.addEventListener("click", sendChatMessage);

chatInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter") {
        sendChatMessage();
    }

});
