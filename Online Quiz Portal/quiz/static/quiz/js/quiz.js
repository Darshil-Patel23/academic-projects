/* QuizMaster Pro — quiz.js */

document.addEventListener('DOMContentLoaded', function () {

  // ---- QUIZ TIMER ----
  const timerEl = document.getElementById('quiz-timer');
  if (timerEl) {
    let timeLeft = parseInt(timerEl.dataset.seconds || '300');
    const timeTakenInput = document.getElementById('time-taken');
    const totalTime = timeLeft;

    const tick = setInterval(() => {
      timeLeft--;
      if (timeTakenInput) timeTakenInput.value = totalTime - timeLeft;

      const m = Math.floor(timeLeft / 60);
      const s = timeLeft % 60;
      timerEl.textContent = `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;

      timerEl.classList.remove('warning', 'danger');
      if (timeLeft <= 60 && timeLeft > 20) timerEl.classList.add('warning');
      else if (timeLeft <= 20) timerEl.classList.add('danger');

      if (timeLeft <= 0) {
        clearInterval(tick);
        document.getElementById('quiz-form')?.submit();
      }
    }, 1000);
  }

  // ---- QUESTION NAVIGATION ----
  const questions = document.querySelectorAll('.question-block');
  const dots = document.querySelectorAll('.q-dot');
  const progressFill = document.querySelector('.progress-fill');
  const progressLabel = document.querySelector('.progress-label-text');
  let currentIndex = 0;

  function showQuestion(idx) {
    questions.forEach((q, i) => {
      q.classList.toggle('active', i === idx);
    });
    dots.forEach((d, i) => {
      d.classList.toggle('current', i === idx);
    });
    currentIndex = idx;
    updateProgress();
    updateNavButtons();
  }

  function updateProgress() {
    const answered = countAnswered();
    const pct = questions.length ? (answered / questions.length) * 100 : 0;
    if (progressFill) progressFill.style.width = pct + '%';
    if (progressLabel) progressLabel.textContent = `${answered} / ${questions.length}`;
  }

  function countAnswered() {
    let count = 0;
    questions.forEach((q, i) => {
      const inputs = q.querySelectorAll('input[type="radio"]');
      if ([...inputs].some(inp => inp.checked)) {
        count++;
        if (dots[i]) dots[i].classList.add('answered');
      }
    });
    return count;
  }

  function updateNavButtons() {
    const prevBtn = document.getElementById('prev-btn');
    const nextBtn = document.getElementById('next-btn');
    const submitBtn = document.getElementById('submit-btn');
    const isLast = currentIndex === questions.length - 1;

    if (prevBtn) prevBtn.disabled = currentIndex === 0;
    if (nextBtn) nextBtn.style.display = isLast ? 'none' : 'inline-flex';
    if (submitBtn) submitBtn.style.display = isLast ? 'inline-flex' : 'none';
  }

  document.getElementById('next-btn')?.addEventListener('click', () => {
    if (currentIndex < questions.length - 1) showQuestion(currentIndex + 1);
  });

  document.getElementById('prev-btn')?.addEventListener('click', () => {
    if (currentIndex > 0) showQuestion(currentIndex - 1);
  });

  dots.forEach((dot, i) => {
    dot.addEventListener('click', () => showQuestion(i));
  });

  // Track answers in real-time
  document.querySelectorAll('input[type="radio"]').forEach(inp => {
    inp.addEventListener('change', updateProgress);
  });

  // Init first question
  if (questions.length) showQuestion(0);

  // ---- SUBMIT CONFIRMATION ----
  document.getElementById('quiz-form')?.addEventListener('submit', function (e) {
    const answered = countAnswered();
    const unanswered = questions.length - answered;
    if (unanswered > 0) {
      if (!confirm(`You have ${unanswered} unanswered question(s). Submit anyway?`)) {
        e.preventDefault();
      }
    }
  });

  // ---- ALERT AUTO-DISMISS ----
  document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
      alert.style.transition = 'opacity 0.5s';
      alert.style.opacity = '0';
      setTimeout(() => alert.remove(), 500);
    }, 4000);
  });

  // ---- RESULT SCORE ANIMATION ----
  const scoreEl = document.querySelector('.animated-score');
  if (scoreEl) {
    const target = parseFloat(scoreEl.dataset.score || '0');
    let current = 0;
    const step = target / 60;
    const anim = setInterval(() => {
      current = Math.min(current + step, target);
      scoreEl.textContent = Math.round(current) + '%';
      if (current >= target) clearInterval(anim);
    }, 16);
  }

  // ---- SMOOTH SCROLL for anchor links ----
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const target = document.querySelector(a.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth' });
      }
    });
  });

});
