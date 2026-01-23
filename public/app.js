// Example texts
const examples = {
    technical: `Machine learning models require careful evaluation to ensure they perform well on real-world data. Different metrics measure different aspects of performance, such as accuracy, precision, recall, and F1 score. It's important to select appropriate evaluation criteria based on the specific use case and potential impacts. Cross-validation techniques help assess model generalization, while confusion matrices provide detailed insights into classification performance.`,

    marketing: `Discover the absolutely amazing new product that everyone is talking about! This revolutionary solution will completely transform your life forever. You'll never find anything better on the market. Don't miss this incredible opportunity - order now and experience the best thing that's ever happened to you!`,

    casual: `Hey everyone! I wanted to share some thoughts about my recent experience with remote work. It's been quite a journey, to be honest. There are definitely pros and cons. On one hand, the flexibility is great and I love not having to commute. On the other hand, I sometimes miss the social interaction of an office. Overall, I think it's working out pretty well for me.`
};

// DOM elements
const textInput = document.getElementById('textInput');
const evaluateBtn = document.getElementById('evaluateBtn');
const loadingIndicator = document.getElementById('loadingIndicator');
const resultsSection = document.getElementById('resultsSection');
const resultsContainer = document.getElementById('resultsContainer');
const warningsDiv = document.getElementById('warnings');
const downloadBtn = document.getElementById('downloadBtn');

let currentReport = null;

// Example buttons
document.querySelectorAll('.btn-example').forEach(btn => {
    btn.addEventListener('click', () => {
        const example = btn.dataset.example;
        textInput.value = examples[example];
    });
});

// Evaluate button
evaluateBtn.addEventListener('click', async () => {
    const text = textInput.value.trim();

    if (!text) {
        alert('Please enter some text to evaluate');
        return;
    }

    const options = {
        enable_readability: document.getElementById('enableReadability').checked,
        enable_coherence: document.getElementById('enableCoherence').checked,
        enable_sentiment: document.getElementById('enableSentiment').checked,
        enable_bias: document.getElementById('enableBias').checked
    };

    // Show loading, hide results
    evaluateBtn.disabled = true;
    loadingIndicator.style.display = 'block';
    resultsSection.style.display = 'none';

    try {
        const response = await fetch('/api/evaluate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text, ...options })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        currentReport = data;
        displayResults(data);

        // Show results
        resultsSection.style.display = 'block';

        // Scroll to results
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });

    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while evaluating the text. Please try again.');
    } finally {
        evaluateBtn.disabled = false;
        loadingIndicator.style.display = 'none';
    }
});

// Download button
downloadBtn.addEventListener('click', () => {
    if (!currentReport) return;

    const dataStr = JSON.stringify(currentReport, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);

    const link = document.createElement('a');
    link.href = url;
    link.download = `text-eval-report-${Date.now()}.json`;
    link.click();

    URL.revokeObjectURL(url);
});

function displayResults(report) {
    // Clear previous results
    resultsContainer.innerHTML = '';
    warningsDiv.style.display = 'none';
    warningsDiv.innerHTML = '';

    // Display warnings if any
    if (report.warnings && report.warnings.length > 0) {
        warningsDiv.style.display = 'block';
        warningsDiv.innerHTML = `
            <h3>⚠️ Warnings</h3>
            <ul>
                ${report.warnings.map(w => `<li>${w}</li>`).join('')}
            </ul>
        `;
    }

    // Display each metric
    const results = report.results;

    if (results.readability) {
        resultsContainer.appendChild(createReadabilityCard(results.readability));
    }

    if (results.coherence) {
        resultsContainer.appendChild(createCoherenceCard(results.coherence));
    }

    if (results.sentiment) {
        resultsContainer.appendChild(createSentimentCard(results.sentiment));
    }

    if (results.bias) {
        resultsContainer.appendChild(createBiasCard(results.bias));
    }

    // Display overall assessment
    if (report.assessment && report.assessment.length > 0) {
        resultsContainer.appendChild(createAssessmentCard(report.assessment));
    }
}

function createReadabilityCard(data) {
    const card = document.createElement('div');
    card.className = 'metric-card';

    card.innerHTML = `
        <h3>📖 Readability Metrics</h3>
        <div class="metric-grid">
            <div class="metric-item">
                <span class="metric-label">Reading Level:</span>
                <span class="metric-value">${data.reading_level}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Flesch Reading Ease:</span>
                <span class="metric-value">${data.flesch_reading_ease.toFixed(1)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Flesch-Kincaid Grade:</span>
                <span class="metric-value">${data.flesch_kincaid_grade.toFixed(1)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Gunning Fog Index:</span>
                <span class="metric-value">${data.gunning_fog.toFixed(1)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Word Count:</span>
                <span class="metric-value">${data.word_count}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Sentence Count:</span>
                <span class="metric-value">${data.sentence_count}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Avg Words/Sentence:</span>
                <span class="metric-value">${data.avg_words_per_sentence.toFixed(1)}</span>
            </div>
        </div>
    `;

    return card;
}

function createCoherenceCard(data) {
    const card = document.createElement('div');
    card.className = 'metric-card';

    card.innerHTML = `
        <h3>🔗 Coherence Metrics</h3>
        <div class="metric-grid">
            <div class="metric-item">
                <span class="metric-label">Coherence Score:</span>
                <span class="metric-value">${data.coherence_score.toFixed(2)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Lexical Diversity:</span>
                <span class="metric-value">${data.lexical_diversity.toFixed(2)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Sentence Count:</span>
                <span class="metric-value">${data.sentence_count}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Paragraph Count:</span>
                <span class="metric-value">${data.paragraph_count}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Transition Words:</span>
                <span class="metric-value">${data.transition_words}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Sentence Length Variance:</span>
                <span class="metric-value">${data.sentence_length_variance.toFixed(1)}</span>
            </div>
        </div>
    `;

    return card;
}

function createSentimentCard(data) {
    const card = document.createElement('div');
    card.className = 'metric-card';

    const sentimentEmoji = {
        'positive': '😊',
        'negative': '😟',
        'neutral': '😐'
    };

    card.innerHTML = `
        <h3>💭 Sentiment Analysis</h3>
        <div class="metric-grid">
            <div class="metric-item">
                <span class="metric-label">Sentiment:</span>
                <span class="metric-value">${sentimentEmoji[data.sentiment]} ${data.sentiment}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Polarity:</span>
                <span class="metric-value">${data.polarity.toFixed(2)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Subjectivity:</span>
                <span class="metric-value">${data.subjectivity.toFixed(2)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Emotional Intensity:</span>
                <span class="metric-value">${data.emotional_intensity.toFixed(2)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Positive Words:</span>
                <span class="metric-value">${data.positive_word_count}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Negative Words:</span>
                <span class="metric-value">${data.negative_word_count}</span>
            </div>
        </div>
    `;

    return card;
}

function createBiasCard(data) {
    const card = document.createElement('div');
    card.className = 'metric-card';

    card.innerHTML = `
        <h3>⚖️ Bias Detection</h3>
        <div class="metric-grid">
            <div class="metric-item">
                <span class="metric-label">Gender Bias Score:</span>
                <span class="metric-value">${data.gender_bias_score.toFixed(2)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Absolute Language:</span>
                <span class="metric-value">${data.absolute_language_score.toFixed(3)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Loaded Language:</span>
                <span class="metric-value">${data.loaded_language_score.toFixed(3)}</span>
            </div>
            <div class="metric-item">
                <span class="metric-label">Stereotype Indicators:</span>
                <span class="metric-value">${data.stereotype_indicators}</span>
            </div>
        </div>
        <div style="margin-top: 1rem; padding: 0.75rem; background: ${
            data.bias_warning === 'No significant bias detected' ? '#f0fdf4' : '#fef3c7'
        }; border-radius: 0.375rem;">
            <strong>Status:</strong> ${data.bias_warning}
        </div>
    `;

    return card;
}

function createAssessmentCard(assessment) {
    const card = document.createElement('div');
    card.className = 'assessment';

    card.innerHTML = `
        <h3>Overall Assessment</h3>
        <ul>
            ${assessment.map(item => `<li>${item}</li>`).join('')}
        </ul>
    `;

    return card;
}
