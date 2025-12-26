"""
🌟 Maya Pro - Enhanced Virtual Assistant
More features, same clean interface!
"""

import http.server
import socketserver
import webbrowser
import threading
import json
import urllib.request
import urllib.error
import random

PORT = 5000

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Maya - Your Virtual Assistant</title>
    <style>
        :root {
            --primary: #4f46e5;
            --primary-light: #818cf8;
            --success: #10b981;
            --danger: #ef4444;
            --bg-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: var(--bg-gradient);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 1000px;
            background: rgba(255, 255, 255, 0.98);
            border-radius: 24px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
            overflow: hidden;
            animation: slideIn 0.5s ease-out;
        }

        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .header {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
            color: white;
            padding: 50px 40px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .header::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url("data:image/svg+xml,%3Csvg width='100' height='100' viewBox='0 0 100 100' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M11 18c3.866 0 7-3.134 7-7s-3.134-7-7-7-7 3.134-7 7 3.134 7 7 7zm48 25c3.866 0 7-3.134 7-7s-3.134-7-7-7-7 3.134-7 7 3.134 7 7 7zm-43-7c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zm63 31c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zM34 90c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zm56-76c1.657 0 3-1.343 3-3s-1.343-3-3-3-3 1.343-3 3 1.343 3 3 3zM12 86c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm28-65c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm23-11c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm-6 60c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm29 22c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zM32 63c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm57-13c2.76 0 5-2.24 5-5s-2.24-5-5-5-5 2.24-5 5 2.24 5 5 5zm-9-21c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM60 91c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM35 41c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2zM12 60c1.105 0 2-.895 2-2s-.895-2-2-2-2 .895-2 2 .895 2 2 2z' fill='%23ffffff' fill-opacity='0.1' fill-rule='evenodd'/%3E%3C/svg%3E");
            opacity: 0.1;
        }

        .title {
            font-size: 3rem;
            font-weight: 300;
            margin-bottom: 10px;
            letter-spacing: -1px;
            position: relative;
            display: inline-block;
        }

        .title::after {
            content: '';
            position: absolute;
            bottom: -10px;
            left: 50%;
            transform: translateX(-50%);
            width: 60px;
            height: 4px;
            background: rgba(255, 255, 255, 0.8);
            border-radius: 2px;
        }

        .subtitle {
            font-size: 1.2rem;
            opacity: 0.9;
            font-weight: 300;
            margin-top: 20px;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
            line-height: 1.6;
        }

        .content {
            padding: 50px;
        }

        .search-section {
            background: #f8fafc;
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 40px;
            border: 2px dashed #e2e8f0;
            transition: all 0.3s ease;
        }

        .search-section:focus-within {
            border-color: var(--primary);
            border-style: solid;
            transform: translateY(-5px);
            box-shadow: 0 20px 40px rgba(79, 70, 229, 0.1);
        }

        .input-label {
            display: block;
            font-size: 1.1rem;
            color: #475569;
            margin-bottom: 15px;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .input-label i {
            color: var(--primary);
        }

        .input-wrapper {
            position: relative;
            margin-bottom: 20px;
        }

        .input-field {
            width: 100%;
            padding: 18px 24px;
            font-size: 1.2rem;
            border: 2px solid #e2e8f0;
            border-radius: 12px;
            background: white;
            transition: all 0.3s ease;
            font-family: inherit;
            padding-right: 120px;
        }

        .input-field:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 4px rgba(79, 70, 229, 0.1);
        }

        .input-field::placeholder {
            color: #94a3b8;
        }

        .btn {
            background: linear-gradient(to right, var(--success), #34d399);
            color: white;
            border: none;
            padding: 18px 40px;
            font-size: 1.2rem;
            font-weight: 500;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: inherit;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            width: 100%;
        }

        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 15px 30px rgba(16, 185, 129, 0.3);
        }

        .btn:active {
            transform: translateY(-1px);
        }

        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }

        .quick-topics {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 25px;
        }

        .topic-btn {
            background: white;
            border: 2px solid #e2e8f0;
            border-radius: 10px;
            padding: 15px;
            font-size: 1rem;
            color: #475569;
            cursor: pointer;
            transition: all 0.2s ease;
            text-align: center;
        }

        .topic-btn:hover {
            border-color: var(--primary-light);
            color: var(--primary);
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.05);
        }

        .result-container {
            animation: fadeIn 0.5s ease-out;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        .result-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 25px;
        }

        .result-title {
            font-size: 1.8rem;
            color: #1e293b;
            font-weight: 600;
        }

        .result-meta {
            display: flex;
            gap: 15px;
            align-items: center;
        }

        .meta-item {
            display: flex;
            align-items: center;
            gap: 5px;
            color: #64748b;
            font-size: 0.9rem;
        }

        .result-box {
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            border-radius: 16px;
            padding: 35px;
            margin-bottom: 30px;
            border-left: 5px solid var(--primary);
            position: relative;
        }

        .result-box::before {
            content: '"';
            position: absolute;
            top: 20px;
            left: 20px;
            font-size: 4rem;
            color: var(--primary-light);
            opacity: 0.2;
            font-family: serif;
        }

        .result-text {
            line-height: 1.8;
            color: #334155;
            font-size: 1.1rem;
            position: relative;
            z-index: 1;
        }

        .image-gallery {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
            margin: 30px 0;
        }

        .image-card {
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
            cursor: pointer;
        }

        .image-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
        }

        .gallery-image {
            width: 100%;
            height: 200px;
            object-fit: cover;
            transition: transform 0.3s ease;
        }

        .image-card:hover .gallery-image {
            transform: scale(1.05);
        }

        .controls {
            display: flex;
            gap: 15px;
            margin-top: 30px;
        }

        .controls .btn {
            flex: 1;
        }

        .speak-btn {
            background: linear-gradient(to right, var(--primary), var(--primary-light));
        }

        .stop-btn {
            background: linear-gradient(to right, var(--danger), #f87171);
        }

        .download-btn {
            background: linear-gradient(to right, #8b5cf6, #a78bfa);
        }

        .loading {
            text-align: center;
            padding: 40px;
        }

        .spinner {
            width: 60px;
            height: 60px;
            border: 4px solid #f3f3f3;
            border-top: 4px solid var(--primary);
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }

        .voice-indicator {
            background: linear-gradient(135deg, var(--primary), var(--primary-light));
            color: white;
            padding: 15px 25px;
            border-radius: 25px;
            display: inline-flex;
            align-items: center;
            gap: 10px;
            margin-top: 20px;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.7; }
        }

        .error {
            background: linear-gradient(135deg, #fee2e2, #fecaca);
            color: #dc2626;
            padding: 25px;
            border-radius: 12px;
            margin: 20px 0;
            border-left: 5px solid #dc2626;
            animation: shake 0.5s ease-in-out;
        }

        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-10px); }
            75% { transform: translateX(10px); }
        }

        .success {
            background: linear-gradient(135deg, #d1fae5, #a7f3d0);
            color: #065f46;
            padding: 25px;
            border-radius: 12px;
            margin: 20px 0;
            border-left: 5px solid var(--success);
        }

        .footer {
            text-align: center;
            padding: 30px;
            color: #64748b;
            font-size: 0.95rem;
            border-top: 1px solid #e2e8f0;
            background: #f8fafc;
        }

        .footer-links {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin-top: 15px;
        }

        .footer-link {
            color: var(--primary);
            text-decoration: none;
            transition: color 0.3s ease;
        }

        .footer-link:hover {
            color: var(--primary-light);
            text-decoration: underline;
        }

        .typing {
            border-right: 2px solid var(--primary);
            animation: blink 1s infinite;
        }

        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0; }
        }

        @media (max-width: 768px) {
            .container {
                border-radius: 16px;
            }

            .header {
                padding: 40px 20px;
            }

            .title {
                font-size: 2.2rem;
            }

            .content {
                padding: 30px;
            }

            .controls {
                flex-direction: column;
            }

            .result-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 15px;
            }

            .image-gallery {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1 class="title">Maya</h1>
            <p class="subtitle">
                Your intelligent virtual assistant. Ask me anything about science, history, 
                technology, art, or any topic you're curious about.
            </p>
        </div>

        <div class="content">
            <div class="search-section">
                <label class="input-label">
                    <span>🔍</span>
                    What would you like to learn about?
                </label>

                <div class="input-wrapper">
                    <input 
                        type="text" 
                        id="topicInput" 
                        class="input-field" 
                        placeholder="Type your topic here... (e.g., Quantum Computing, Renaissance Art, Machine Learning)"
                        autocomplete="off"
                        autofocus
                    >
                    <div style="position: absolute; right: 10px; top: 50%; transform: translateY(-50%);">
                        <button onclick="searchTopic()" style="padding: 10px 20px; background: var(--primary); color: white; border: none; border-radius: 8px; cursor: pointer;">
                            Search
                        </button>
                    </div>
                </div>

                <p style="color: #64748b; margin: 15px 0; font-size: 0.95rem;">
                    💡 <strong>Try these quick topics:</strong>
                </p>

                <div class="quick-topics">
                    <div class="topic-btn" onclick="setTopic('Artificial Intelligence')">🤖 AI</div>
                    <div class="topic-btn" onclick="setTopic('Black Holes')">🌌 Space</div>
                    <div class="topic-btn" onclick="setTopic('Leonardo da Vinci')">🎨 Art</div>
                    <div class="topic-btn" onclick="setTopic('Quantum Physics')">⚛️ Physics</div>
                    <div class="topic-btn" onclick="setTopic('Ancient Rome')">🏛️ History</div>
                    <div class="topic-btn" onclick="setTopic('Climate Change')">🌍 Environment</div>
                </div>
            </div>

            <div class="loading" id="loading" style="display: none;">
                <div class="spinner"></div>
                <p style="margin-top: 15px; color: #64748b;">
                    Searching Wikipedia and preparing your explanation...
                    <span id="loadingText" class="typing"></span>
                </p>
            </div>

            <div class="message" id="message" style="display: none;"></div>
            <div class="error" id="error" style="display: none;"></div>

            <div class="result-container" id="resultContainer" style="display: none;">
                <div class="result-header">
                    <h2 class="result-title" id="resultTitle"></h2>
                    <div class="result-meta">
                        <span class="meta-item" id="wordCount">📝 0 words</span>
                        <span class="meta-item" id="readTime">⏱️ 0 min read</span>
                    </div>
                </div>

                <div class="result-box">
                    <div class="result-text" id="resultText"></div>
                </div>

                <div class="image-gallery" id="imageGallery">
                    <!-- Images will be inserted here -->
                </div>

                <div class="voice-indicator" id="voiceIndicator" style="display: none;">
                    <span>🔊</span>
                    <span>Maya is speaking...</span>
                </div>

                <div class="controls">
                    <button class="btn speak-btn" onclick="speakText()" id="speakBtn">
                        🔊 Listen to Explanation
                    </button>
                    <button class="btn stop-btn" onclick="stopSpeech()" id="stopBtn">
                        ⏹ Stop
                    </button>
                    <button class="btn download-btn" onclick="downloadSummary()" id="downloadBtn">
                        📥 Save Summary
                    </button>
                </div>
            </div>
        </div>

        <div class="footer">
            <p>🌟 <strong>Maya Virtual Assistant</strong> • Powered by Wikipedia & Modern Web APIs</p>
            <div class="footer-links">
                <a href="#" class="footer-link" onclick="showAbout()">About Maya</a>
                <a href="#" class="footer-link" onclick="showTips()">Usage Tips</a>
                <a href="#" class="footer-link" onclick="clearAll()">Clear All</a>
            </div>
        </div>
    </div>

    <script>
        // Initialization
        let currentData = null;
        let isSpeaking = false;
        let speechSynth = window.speechSynthesis;
        let currentUtterance = null;

        // Loading messages for animation
        const loadingMessages = [
            "Searching Wikipedia...",
            "Analyzing information...",
            "Preparing explanation...",
            "Finding relevant images...",
            "Almost ready..."
        ];

        // Quick topics function
        function setTopic(topic) {
            document.getElementById('topicInput').value = topic;
            document.getElementById('topicInput').focus();
        }

        // Animated loading text
        function animateLoadingText() {
            const loadingText = document.getElementById('loadingText');
            let messageIndex = 0;
            let charIndex = 0;

            function typeWriter() {
                if (loadingText.style.display !== 'none') {
                    const currentMessage = loadingMessages[messageIndex];
                    if (charIndex < currentMessage.length) {
                        loadingText.textContent += currentMessage.charAt(charIndex);
                        charIndex++;
                        setTimeout(typeWriter, 50);
                    } else {
                        setTimeout(() => {
                            loadingText.textContent = '';
                            charIndex = 0;
                            messageIndex = (messageIndex + 1) % loadingMessages.length;
                            typeWriter();
                        }, 2000);
                    }
                }
            }

            typeWriter();
        }

        // Main search function
        async function searchTopic() {
            const topic = document.getElementById('topicInput').value.trim();
            const loading = document.getElementById('loading');
            const error = document.getElementById('error');
            const message = document.getElementById('message');
            const resultContainer = document.getElementById('resultContainer');

            if (!topic) {
                showError('Please enter a topic to learn about');
                document.getElementById('topicInput').focus();
                return;
            }

            // Reset and show loading
            stopSpeech();
            loading.style.display = 'block';
            error.style.display = 'none';
            message.style.display = 'none';
            resultContainer.style.display = 'none';

            // Start loading animation
            animateLoadingText();

            try {
                // Get summary from Wikipedia
                const response = await fetch(`https://en.wikipedia.org/api/rest_v1/page/summary/${encodeURIComponent(topic)}`);

                if (!response.ok) {
                    throw new Error('Topic not found. Please try a different search term.');
                }

                const data = await response.json();
                currentData = data;

                // Calculate metrics
                const wordCount = data.extract.split(' ').length;
                const readTime = Math.ceil(wordCount / 200); // 200 words per minute

                // Update UI
                document.getElementById('resultTitle').textContent = data.title;
                document.getElementById('resultText').textContent = data.extract;
                document.getElementById('wordCount').textContent = `📝 ${wordCount} words`;
                document.getElementById('readTime').textContent = `⏱️ ${readTime} min read`;

                // Show success message
                showMessage(`✅ Successfully found information about "${data.title}"`);

                // Load images (try to get more than just thumbnail)
                loadImages(topic);

                // Show result container with animation
                setTimeout(() => {
                    loading.style.display = 'none';
                    resultContainer.style.display = 'block';
                    resultContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }, 500);

            } catch (err) {
                loading.style.display = 'none';
                showError(err.message || 'Could not fetch information. Please check your connection and try again.');
            }
        }

        // Load additional images
        async function loadImages(topic) {
            const gallery = document.getElementById('imageGallery');
            gallery.innerHTML = '<p style="color: #64748b; text-align: center;">Loading images...</p>';

            try {
                // Get page HTML to extract images
                const response = await fetch(`https://en.wikipedia.org/w/api.php?action=query&titles=${encodeURIComponent(topic)}&prop=images&format=json&origin=*`);
                const data = await response.json();

                let imagesHTML = '';
                let imagesLoaded = 0;

                // Get the first few images
                const pages = data.query.pages;
                const pageId = Object.keys(pages)[0];

                if (pages[pageId].images) {
                    const imageNames = pages[pageId].images.slice(0, 6).map(img => img.title);

                    // Load each image
                    for (const imageName of imageNames) {
                        try {
                            const imgResponse = await fetch(`https://en.wikipedia.org/w/api.php?action=query&titles=${encodeURIComponent(imageName)}&prop=imageinfo&iiprop=url&format=json&origin=*`);
                            const imgData = await imgResponse.json();
                            const imgPages = imgData.query.pages;
                            const imgPageId = Object.keys(imgPages)[0];

                            if (imgPages[imgPageId].imageinfo) {
                                const imgUrl = imgPages[imgPageId].imageinfo[0].url;
                                imagesHTML += `
                                    <div class="image-card" onclick="openImage('${imgUrl}')">
                                        <img src="${imgUrl}" alt="${imageName}" class="gallery-image" 
                                             onerror="this.style.display='none'">
                                    </div>
                                `;
                                imagesLoaded++;
                            }
                        } catch (e) {
                            console.log('Could not load image:', imageName);
                        }
                    }
                }

                // Add the thumbnail from summary if available
                if (currentData && currentData.thumbnail && currentData.thumbnail.source) {
                    imagesHTML = `
                        <div class="image-card" onclick="openImage('${currentData.thumbnail.source}')">
                            <img src="${currentData.thumbnail.source}" alt="Main image" class="gallery-image">
                            <div style="padding: 10px; text-align: center; color: #475569; font-size: 0.9rem;">
                                Main Image
                            </div>
                        </div>
                    ` + imagesHTML;
                }

                if (imagesLoaded > 0 || currentData?.thumbnail) {
                    gallery.innerHTML = imagesHTML;
                } else {
                    gallery.innerHTML = '<p style="color: #64748b; text-align: center; padding: 20px;">No images available for this topic</p>';
                }

            } catch (err) {
                console.error('Error loading images:', err);
                gallery.innerHTML = '<p style="color: #dc2626; text-align: center; padding: 20px;">Could not load additional images</p>';
            }
        }

        // Text-to-speech function
        function speakText() {
            if (!currentData || !currentData.extract) {
                showError('No text to speak. Please search for a topic first.');
                return;
            }

            if (!('speechSynthesis' in window)) {
                showError('Your browser does not support speech synthesis. Try Chrome or Edge.');
                return;
            }

            // Stop any ongoing speech
            stopSpeech();

            const text = currentData.extract;
            currentUtterance = new SpeechSynthesisUtterance(text);

            // Configure voice
            currentUtterance.rate = 1.0;  // Normal speed
            currentUtterance.pitch = 1.0;
            currentUtterance.volume = 1.0;

            // Get and select the best voice
            const voices = speechSynth.getVoices();
            const preferredVoices = [
                'Google US English', 'Microsoft Zira', 'Samantha',
                'Karen', 'Tessa', 'Victoria', 'Microsoft Hazel'
            ];

            let selectedVoice = voices.find(v => 
                preferredVoices.some(name => v.name.includes(name))
            );

            // Fallback to any English voice
            if (!selectedVoice) {
                selectedVoice = voices.find(v => v.lang.startsWith('en-'));
            }

            if (selectedVoice) {
                currentUtterance.voice = selectedVoice;
            }

            // Show voice indicator
            const indicator = document.getElementById('voiceIndicator');
            indicator.style.display = 'inline-flex';

            // Update button states
            const speakBtn = document.getElementById('speakBtn');
            speakBtn.disabled = true;
            speakBtn.innerHTML = '🔊 Speaking...';
            isSpeaking = true;

            // Event handlers
            currentUtterance.onend = () => {
                indicator.style.display = 'none';
                speakBtn.disabled = false;
                speakBtn.innerHTML = '🔊 Listen to Explanation';
                isSpeaking = false;
            };

            currentUtterance.onerror = (e) => {
                console.error('Speech error:', e);
                indicator.style.display = 'none';
                speakBtn.disabled = false;
                speakBtn.innerHTML = '🔊 Listen to Explanation';
                isSpeaking = false;
                showError('Could not speak the text. Please try again.');
            };

            // Start speaking
            speechSynth.speak(currentUtterance);
        }

        // Stop speech
        function stopSpeech() {
            if (speechSynth.speaking) {
                speechSynth.cancel();

                const indicator = document.getElementById('voiceIndicator');
                indicator.style.display = 'none';

                const speakBtn = document.getElementById('speakBtn');
                speakBtn.disabled = false;
                speakBtn.innerHTML = '🔊 Listen to Explanation';
                isSpeaking = false;
            }
        }

        // Download summary as text file
        function downloadSummary() {
            if (!currentData) {
                showError('No summary to download. Please search for a topic first.');
                return;
            }

            const content = `
MAYA Virtual Assistant - Summary Report
=======================================

Topic: ${currentData.title}
Date: ${new Date().toLocaleDateString()}

SUMMARY:
${currentData.extract}

---
Generated by Maya Virtual Assistant
            `;

            const blob = new Blob([content], { type: 'text/plain' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `maya-summary-${currentData.title.toLowerCase().replace(/\s+/g, '-')}.txt`;
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);

            showMessage('✅ Summary downloaded successfully!');
        }

        // Open image in new tab
        function openImage(url) {
            window.open(url, '_blank');
        }

        // Show about info
        function showAbout() {
            showMessage(`
                🌟 <strong>About Maya</strong><br><br>
                Maya is your intelligent virtual assistant that helps you learn about any topic instantly.<br><br>
                Features:<br>
                • Instant Wikipedia search<br>
                • High-quality text-to-speech<br>
                • Relevant image gallery<br>
                • Downloadable summaries<br>
                • Clean, modern interface<br><br>
                No installations needed - just ask and learn!
            `);
        }

        // Show usage tips
        function showTips() {
            showMessage(`
                💡 <strong>Usage Tips</strong><br><br>
                1. Be specific with your topics for better results<br>
                2. Click on images to view them in full size<br>
                3. Use the quick topic buttons for inspiration<br>
                4. Download summaries for offline reading<br>
                5. Adjust speaking speed in your browser settings<br>
                6. Try scientific, historical, or technical topics
            `);
        }

        // Clear all content
        function clearAll() {
            document.getElementById('topicInput').value = '';
            document.getElementById('topicInput').focus();
            document.getElementById('resultContainer').style.display = 'none';
            document.getElementById('error').style.display = 'none';
            document.getElementById('message').style.display = 'none';
            stopSpeech();

            showMessage('✨ Ready for a new topic! What would you like to learn about?');
        }

        // Helper functions
        function showError(message) {
            const error = document.getElementById('error');
            error.innerHTML = message;
            error.style.display = 'block';
            error.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }

        function showMessage(message) {
            const msg = document.getElementById('message');
            msg.innerHTML = message;
            msg.style.display = 'block';
            setTimeout(() => msg.style.display = 'none', 5000);
        }

        // Event listeners
        document.getElementById('topicInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                searchTopic();
            }
        });

        // Auto-focus on input
        document.getElementById('topicInput').focus();

        // Initial greeting
        window.addEventListener('load', () => {
            setTimeout(() => {
                showMessage(`
                    👋 <strong>Hello, I'm Maya!</strong><br><br>
                    I'm your virtual assistant ready to help you learn about any topic.<br>
                    Simply type what you're curious about and I'll explain it with text, images, and voice.
                `);

                // Auto-speak greeting
                if ('speechSynthesis' in window) {
                    const greeting = new SpeechSynthesisUtterance(
                        "Hello, I'm Maya, your virtual assistant. I can help you learn about any topic. Just type what you're curious about and I'll explain it to you."
                    );
                    greeting.rate = 1.0;
                    speechSynth.speak(greeting);
                }
            }, 1000);
        });

        // Load voices when available
        if ('speechSynthesis' in window) {
            speechSynth.onvoiceschanged = () => {
                console.log('Voices loaded:', speechSynth.getVoices().length);
            };
        }
    </script>
</body>
</html>
'''


class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()


def run_server():
    with socketserver.TCPServer(("", PORT), RequestHandler) as httpd:
        print("\n" + "=" * 60)
        print("   🌟 MAYA PRO - Enhanced Virtual Assistant")
        print("=" * 60)
        print("\n   🚀 Server is running!")
        print(f"   🌐 Open in browser: http://localhost:{PORT}")
        print("\n   ✨ Features:")
        print("   • Multiple image gallery")
        print("   • Quick topic buttons")
        print("   • Downloadable summaries")
        print("   • Word count & read time")
        print("   • Animated loading")
        print("   • Better voice selection")
        print("=" * 60)
        print("   Press Ctrl+C to stop the server\n")
        httpd.serve_forever()


if __name__ == "__main__":
    # Open browser automatically
    threading.Thread(
        target=lambda: webbrowser.open(f'http://localhost:{PORT}'),
        daemon=True
    ).start()

    # Run server
    try:
        run_server()
    except KeyboardInterrupt:
        print("\n\n👋 Maya says goodbye! Thanks for learning with me!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("   Try using a different port or check if port 5000 is already in use.")