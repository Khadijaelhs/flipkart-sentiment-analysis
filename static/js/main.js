// Suite de static/js/main.js

function displayResult(data) {
    const resultArea = $('#resultArea');
    const sentiment = data.sentiment;
    
    // Traduction des sentiments
    let sentimentText = '';
    let icon = '';
    let bgColor = '';
    switch(sentiment) {
        case 'positif':
            sentimentText = 'POSITIF 😊';
            icon = '😊';
            bgColor = 'linear-gradient(135deg, #90EE90, #98FB98)';
            break;
        case 'neutre':
            sentimentText = 'NEUTRE 😐';
            icon = '😐';
            bgColor = 'linear-gradient(135deg, #87CEEB, #ADD8E6)';
            break;
        case 'negatif':
            sentimentText = 'NÉGATIF 😞';
            icon = '😞';
            bgColor = 'linear-gradient(135deg, #FFB6C1, #FFC0CB)';
            break;
    }
    
    // Mise à jour des éléments
    $('#sentimentIcon').html(data.icon || icon);
    $('#sentimentIcon').css('animation', 'bounce 0.5s ease');
    $('#sentimentLabel').html(sentimentText);
    $('#sentimentLabel').css('background', bgColor);
    $('#sentimentLabel').css({
        'display': 'inline-block',
        'padding': '8px 20px',
        'border-radius': '50px',
        'color': 'white',
        'text-shadow': '1px 1px 2px rgba(0,0,0,0.2)'
    });
    
    // Barre de confiance
    const confidence = Math.round(data.confidence * 100);
    $('#confidenceFill').css('width', confidence + '%');
    $('#confidenceText').html(`<i class="fas fa-chart-line me-1"></i>Confiance: ${confidence}%`);
    
    // Texte original
    let originalPreview = data.original_text;
    if (originalPreview.length > 200) {
        originalPreview = originalPreview.substring(0, 200) + '...';
    }
    $('#originalText').html(originalPreview);
    
    // Animation d'apparition
    resultArea.fadeIn('slow');
    
    // Ajout d'un effet sonore (optionnel - commenté par défaut)
    // playSentimentSound(sentiment);
    
    // Confetti pour les sentiments positifs
    if (sentiment === 'positif' && confidence > 70) {
        showConfetti();
    }
}

function showNotification(message, type) {
    // Créer une notification toast
    const toast = $(`
        <div class="toast-notification ${type}">
            <i class="fas ${type === 'success' ? 'fa-check-circle' : type === 'warning' ? 'fa-exclamation-triangle' : 'fa-times-circle'} me-2"></i>
            ${message}
        </div>
    `);
    
    $('body').append(toast);
    
    toast.css({
        'position': 'fixed',
        'bottom': '20px',
        'right': '20px',
        'background': type === 'success' ? 'linear-gradient(135deg, #90EE90, #98FB98)' : 
                      type === 'warning' ? 'linear-gradient(135deg, #FFD700, #FFA500)' :
                      'linear-gradient(135deg, #FF6B6B, #FF4757)',
        'color': 'white',
        'padding': '12px 24px',
        'border-radius': '50px',
        'z-index': '9999',
        'box-shadow': '0 5px 20px rgba(0,0,0,0.2)',
        'animation': 'slideIn 0.3s ease'
    });
    
    setTimeout(() => {
        toast.fadeOut(300, function() {
            $(this).remove();
        });
    }, 3000);
}

function showConfetti() {
    // Configuration du confetti
    const duration = 2000;
    const animationEnd = Date.now() + duration;
    const defaults = { startVelocity: 30, spread: 360, ticks: 60, zIndex: 9999 };
    
    function randomInRange(min, max) {
        return Math.random() * (max - min) + min;
    }
    
    const interval = setInterval(function() {
        const timeLeft = animationEnd - Date.now();
        
        if (timeLeft <= 0) {
            return clearInterval(interval);
        }
        
        const particleCount = 50 * (timeLeft / duration);
        
        // Confetti depuis la gauche
        confetti(Object.assign({}, defaults, {
            particleCount,
            origin: { x: randomInRange(0.1, 0.3), y: Math.random() - 0.2 }
        }));
        
        // Confetti depuis la droite
        confetti(Object.assign({}, defaults, {
            particleCount,
            origin: { x: randomInRange(0.7, 0.9), y: Math.random() - 0.2 }
        }));
    }, 250);
}

function animateOnScroll() {
    const elements = document.querySelectorAll('.card');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '0';
                entry.target.style.transform = 'translateY(30px)';
                entry.target.style.transition = 'all 0.5s ease';
                
                setTimeout(() => {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, 100);
                
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });
    
    elements.forEach(el => observer.observe(el));
}

// Fonction pour copier les résultats
function copyResults(sentiment, confidence) {
    const text = `Analyse de sentiment Flipkart\nSentiment: ${sentiment}\nConfiance: ${confidence}%`;
    navigator.clipboard.writeText(text);
    showNotification('Résultats copiés dans le presse-papier!', 'success');
}

// Fonction pour partager les résultats (optionnel)
function shareResults(sentiment, confidence) {
    if (navigator.share) {
        navigator.share({
            title: 'Analyse de Sentiment Flipkart',
            text: `Mon avis a été analysé comme étant ${sentiment} avec ${confidence}% de confiance!`,
            url: window.location.href
        }).catch(() => {});
    } else {
        copyResults(sentiment, confidence);
    }
}

// Auto-resize du textarea
$('#reviewText').on('input', function() {
    this.style.height = 'auto';
    this.style.height = (this.scrollHeight) + 'px';
});

// Raccourci clavier Ctrl+Enter pour soumettre
$('#reviewText').on('keydown', function(e) {
    if ((e.ctrlKey || e.metaKey) && e.keyCode === 13) {
        e.preventDefault();
        analyzeSentiment();
    }
});

// Animation des progress bars au scroll
$(window).on('scroll', function() {
    $('.progress-bar').each(function() {
        const bar = $(this);
        const barPosition = bar.offset().top;
        const windowHeight = $(window).height();
        const scrollPosition = $(window).scrollTop();
        
        if (barPosition < scrollPosition + windowHeight - 100) {
            const width = bar.attr('style').match(/width: (\d+)%?/);
            if (width && bar.data('animated') !== 'true') {
                bar.css('width', '0%');
                setTimeout(() => {
                    bar.css('width', width[1] + '%');
                }, 100);
                bar.data('animated', 'true');
            }
        }
    });
});

// Ajout des styles pour les animations (injectés dynamiquement)
const styleSheet = document.createElement("style");
styleSheet.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    .toast-notification {
        animation: slideIn 0.3s ease;
    }
    
    .btn-analyze:disabled {
        opacity: 0.7;
        cursor: not-allowed;
    }
    
    textarea {
        resize: vertical;
        min-height: 100px;
    }
    
    .model-item {
        margin-bottom: 15px;
    }
    
    .model-item span {
        display: block;
        margin-bottom: 5px;
        font-weight: 500;
        color: #555;
    }
`;
document.head.appendChild(styleSheet);