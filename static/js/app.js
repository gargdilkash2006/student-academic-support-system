/**
 * EduPulse AI — Multi-Tab Controller
 * 1. Subject Marks & Performance Gap Analyzer
 * 2. Exam Result Trajectory Tracker
 * 3. Behavioral ML Predictor (Zenodo Random Forest)
 * 4. Curated YouTube Channels & Notes Library
 */

document.addEventListener('DOMContentLoaded', () => {
  // Theme: Dark / Light / Glow (persisted)
  const THEME_KEY = 'edupulse_theme';
  const themeButtons = document.querySelectorAll('.theme-btn');

  function applyTheme(theme) {
    const next = ['dark', 'light'].includes(theme) ? theme : 'dark';
    document.body.classList.remove('dark-theme', 'light-theme', 'glow-theme');
    document.body.classList.add(`${next}-theme`);
    themeButtons.forEach(btn => {
      btn.classList.toggle('active', btn.dataset.theme === next);
    });
    try {
      localStorage.setItem(THEME_KEY, next);
    } catch (e) { /* ignore */ }

    const historyTab = document.getElementById('viewHistory');
    if (historyTab && historyTab.classList.contains('active')) {
      renderHistoryTab();
    }
  }

  themeButtons.forEach(btn => {
    btn.addEventListener('click', () => applyTheme(btn.dataset.theme));
  });

  try {
    applyTheme(localStorage.getItem(THEME_KEY) || 'dark');
  } catch (e) {
    applyTheme('dark');
  }

  function getChartColors() {
    const light = document.body.classList.contains('light-theme');
    if (light) {
      return { line: '#2563eb', point: '#1d4ed8', stroke: '#ffffff', label: '#0f172a', grid: 'rgba(15, 23, 42, 0.12)', axis: '#64748b', empty: '#64748b' };
    }
    return { line: '#3b82f6', point: '#3b82f6', stroke: '#ffffff', label: '#f8fafc', grid: 'rgba(255,255,255,0.06)', axis: '#64748b', empty: '#64748b' };
  }

  // Global Navigation Tabs
  const navTabBtns = document.querySelectorAll('.nav-tab-btn');
  const tabViews = document.querySelectorAll('.tab-view');

  navTabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      navTabBtns.forEach(b => b.classList.remove('active'));
      tabViews.forEach(v => v.classList.remove('active'));

      btn.classList.add('active');
      const tabId = btn.dataset.tab;
      const targetView = document.getElementById(`view${tabId.charAt(0).toUpperCase() + tabId.slice(1)}`);
      if (targetView) targetView.classList.add('active');

      if (tabId === 'history') renderHistoryTab();
      if (tabId === 'resources') loadResourceDirectory();
    });
  });

  // =========================================================================
  // TAB 1: SUBJECT MARKS & PERFORMANCE GAP ANALYZER
  // =========================================================================
  const subjectInputList = document.getElementById('subjectInputList');
  const btnAddSubjectRow = document.getElementById('btnAddSubjectRow');
  const btnLoadSampleSemester = document.getElementById('btnLoadSampleSemester');
  const btnCalculateSubjectGap = document.getElementById('btnCalculateSubjectGap');

  const statCurrentPct = document.getElementById('statCurrentPct');
  const statTargetPct = document.getElementById('statTargetPct');
  const statGapPct = document.getElementById('statGapPct');
  const statCriticalCount = document.getElementById('statCriticalCount');
  const overallGapBadge = document.getElementById('overallGapBadge');
  const subjectGapCards = document.getElementById('subjectGapCards');

  // Initial Sample Subjects
  const DEFAULT_SUBJECTS = [
    { name: 'Mathematics & Calculus', current: 58, max: 100, target: 85 },
    { name: 'Data Structures & Algorithms', current: 52, max: 100, target: 85 },
    { name: 'Database Management (DBMS)', current: 76, max: 100, target: 85 },
    { name: 'Operating Systems', current: 46, max: 100, target: 80 },
    { name: 'Computer Networks', current: 70, max: 100, target: 85 }
  ];

  function renderSubjectInputRows(subjects) {
    subjectInputList.innerHTML = '';
    subjects.forEach((s, idx) => {
      addSubjectInputRow(s.name, s.current, s.max, s.target);
    });
  }

  function addSubjectInputRow(name = '', current = 60, max = 100, target = 85) {
    const row = document.createElement('div');
    row.className = 'subject-input-row';
    row.innerHTML = `
      <div>
        <span class="row-label">Subject Name</span>
        <input type="text" class="sub-name" value="${name}" placeholder="e.g. Mathematics, DSA">
      </div>
      <div>
        <span class="row-label">Current Marks</span>
        <input type="number" class="sub-current" value="${current}" min="0" max="${max}" step="1">
      </div>
      <div>
        <span class="row-label">Max Marks</span>
        <input type="number" class="sub-max" value="${max}" min="1" max="500" step="1">
      </div>
      <div>
        <span class="row-label">Target Marks</span>
        <input type="number" class="sub-target" value="${target}" min="0" max="${max}" step="1">
      </div>
      <div>
        <span class="row-label">&nbsp;</span>
        <button type="button" class="btn-remove-row" title="Remove Subject">&times;</button>
      </div>
    `;

    row.querySelector('.btn-remove-row').addEventListener('click', () => {
      row.remove();
      if (subjectInputList.children.length === 0) {
        addSubjectInputRow('General Subject', 50, 100, 80);
      }
    });

    subjectInputList.appendChild(row);
  }

  btnAddSubjectRow.addEventListener('click', () => {
    addSubjectInputRow('', 60, 100, 85);
  });

  btnLoadSampleSemester.addEventListener('click', () => {
    renderSubjectInputRows(DEFAULT_SUBJECTS);
    runSubjectGapAnalysis();
    showToast('Loaded standard engineering semester subjects!');
  });

  btnCalculateSubjectGap.addEventListener('click', runSubjectGapAnalysis);

  async function runSubjectGapAnalysis() {
    const rows = subjectInputList.querySelectorAll('.subject-input-row');
    const subjects = [];

    rows.forEach(r => {
      const name = r.querySelector('.sub-name').value.trim() || 'General Subject';
      const current = parseFloat(r.querySelector('.sub-current').value) || 0;
      const max = parseFloat(r.querySelector('.sub-max').value) || 100;
      const target = parseFloat(r.querySelector('.sub-target').value) || max * 0.85;
      subjects.push({
        name: name,
        current_marks: current,
        max_marks: max,
        target_marks: target,
        credits: 3.0
      });
    });

    try {
      const res = await fetch('/api/subject-analysis', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ subjects: subjects })
      });
      const data = await res.json();
      renderSubjectGapResults(data);
    } catch (err) {
      console.error('Gap analysis failed:', err);
      showToast('Error analyzing subject marks gap.');
    }
  }

  function renderSubjectGapResults(data) {
    const summary = data.overall_summary;
    statCurrentPct.textContent = `${summary.current_percentage}%`;
    statTargetPct.textContent = `${summary.target_percentage}%`;
    statGapPct.textContent = summary.overall_gap_percentage > 0 ? `+${summary.overall_gap_percentage}%` : '0% (Met)';
    statCriticalCount.textContent = `${summary.critical_count + summary.high_priority_count}`;

    overallGapBadge.textContent = summary.overall_gap_percentage > 0
      ? `Overall Boost Needed: +${summary.overall_gap_percentage}%`
      : '🌟 Target Met Across All Subjects!';

    subjectGapCards.innerHTML = '';

    data.subjects.forEach(s => {
      const card = document.createElement('div');
      card.className = 'subject-gap-card';

      // Channels HTML
      const channelsHtml = s.youtube_channels.slice(0, 3).map(yt => `
        <a href="${yt.url}" target="_blank" rel="noopener" class="yt-channel-pill">
          <span class="yt-icon">▶</span>
          <span class="yt-name">${yt.name}</span>
          <span class="yt-badge">${yt.badge}</span>
        </a>
      `).join('');

      // Notes HTML
      const notesHtml = s.notes_and_cheatsheets.slice(0, 2).map(n => `
        <a href="${n.url}" target="_blank" rel="noopener" class="notes-link-item">
          <span>📄</span> <strong>${n.title}</strong> — ${n.desc}
        </a>
      `).join('');

      // Progress percentages
      const currentWidth = Math.min(100, Math.max(5, s.current_percentage));
      const targetLeft = Math.min(98, Math.max(5, s.target_percentage));

      card.innerHTML = `
        <div class="gap-card-header">
          <div class="subject-title-group">
            <span class="subject-icon">${s.icon}</span>
            <div>
              <div class="subject-name">${s.name}</div>
              <div class="subject-category">${s.category_name}</div>
            </div>
          </div>
          <div class="gap-urgency-badge" style="background:${s.badge_color}20; color:${s.badge_color}; border:1px solid ${s.badge_color}50;">
            ${s.status}
          </div>
        </div>

        <div class="gap-progress-wrapper">
          <div class="gap-progress-labels">
            <span>Current: <strong>${s.current_marks} / ${s.max_marks}</strong> (${s.current_percentage}%)</span>
            <span>Target Goal: <strong>${s.target_marks} / ${s.max_marks}</strong> (${s.target_percentage}%)</span>
          </div>
          <div class="gap-progress-track">
            <div class="gap-progress-current" style="width:${currentWidth}%; background:${s.badge_color};"></div>
            <div class="gap-progress-target-marker" style="left:${targetLeft}%;" title="Target Goal (${s.target_percentage}%)"></div>
          </div>
        </div>

        <div class="gap-action-box">
          <span class="gap-action-text">⚡ <strong>Action:</strong> ${s.action_summary}</span>
          <span class="suggested-hours-badge">⏱️ ${s.suggested_weekly_hours} hrs/week</span>
        </div>

        <div class="gap-resources-accordion">
          <div class="gap-res-title">Recommended YouTube Channels & Master Playlists:</div>
          <div class="gap-res-channels-grid">
            ${channelsHtml}
          </div>
          <div class="gap-res-title" style="margin-top:0.4rem;">High-Yield Revision Notes & Cheat Sheets:</div>
          <div class="gap-notes-list">
            ${notesHtml}
          </div>
        </div>
      `;
      subjectGapCards.appendChild(card);
    });

    showToast('✨ Subject performance gaps and curated learning channels updated!');
  }


  // =========================================================================
  // TAB 2: EXAM RESULT TRAJECTORY TRACKER
  // =========================================================================
  const trajIcon = document.getElementById('trajIcon');
  const trajStatus = document.getElementById('trajStatus');
  const trajDelta = document.getElementById('trajDelta');
  const trajDesc = document.getElementById('trajDesc');
  const trajectoryChart = document.getElementById('trajectoryChart');
  const examRecordsList = document.getElementById('examRecordsList');
  const btnOpenNewExamModal = document.getElementById('btnOpenNewExamModal');
  const btnClearExamHistory = document.getElementById('btnClearExamHistory');

  // Modal elements
  const examModal = document.getElementById('examModal');
  const btnCloseModal = document.getElementById('btnCloseModal');
  const btnCancelModal = document.getElementById('btnCancelModal');
  const modalExamForm = document.getElementById('modalExamForm');
  const btnAddModalSubject = document.getElementById('btnAddModalSubject');
  const modalSubjectsContainer = document.getElementById('modalSubjectsContainer');

  function getExamHistory() {
    try {
      const stored = localStorage.getItem('edupulse_exam_history');
      if (!stored) return [];
      const parsed = JSON.parse(stored);
      return Array.isArray(parsed) ? parsed : [];
    } catch (e) {
      return [];
    }
  }

  function resetTrajectoryStatus() {
    trajIcon.textContent = '📈';
    trajStatus.textContent = 'Analyzing Academic Trajectory...';
    trajStatus.style.color = '';
    trajDelta.textContent = '--% vs previous';
    trajDelta.style.backgroundColor = '';
    trajDelta.style.color = '';
    trajDesc.textContent = 'Add at least two exam results to evaluate your long-term score momentum and identify improvement trends.';
  }

  function saveExamHistory(history) {
    try {
      localStorage.setItem('edupulse_exam_history', JSON.stringify(history));
    } catch (e) {
      console.warn('LocalStorage error:', e);
    }
  }

  function clearTrajectoryDisplay() {
    examRecordsList.innerHTML = '<p class="text-muted" style="padding:1rem; text-align:center;">No exam results logged yet. Click "+ Record New Exam Result" to begin tracking your trajectory.</p>';
    resetTrajectoryStatus();
    trajectoryChart.replaceChildren();
    renderTrajectoryChart([]);
  }

  function renderHistoryTab() {
    const history = getExamHistory();
    examRecordsList.innerHTML = '';

    if (history.length === 0) {
      examRecordsList.innerHTML = '<p class="text-muted" style="padding:1rem; text-align:center;">No exam results logged yet. Click "+ Record New Exam Result" to begin tracking your trajectory.</p>';
      resetTrajectoryStatus();
      renderTrajectoryChart([]);
      return;
    }

    // Trajectory Status Calculation
    if (history.length < 2) {
      resetTrajectoryStatus();
    } else if (history.length >= 2) {
      const last = history[history.length - 1].percentage;
      const prev = history[history.length - 2].percentage;
      const diff = roundTo1(last - prev);

      if (diff >= 2.0) {
        trajIcon.textContent = '🚀';
        trajStatus.textContent = `Accelerating / Improving Performance Trend (+${diff}%)`;
        trajStatus.style.color = '#10b981';
        trajDelta.textContent = `+${diff}% vs previous`;
        trajDelta.style.backgroundColor = 'rgba(16, 185, 129, 0.15)';
        trajDelta.style.color = '#34d399';
        trajDesc.textContent = `Great momentum! Your latest score (${last}%) shows strong positive acceleration over your previous result (${prev}%). Maintain consistent study habits.`;
      } else if (diff <= -2.0) {
        trajIcon.textContent = '⚠️';
        trajStatus.textContent = `Declining Performance Alert (${diff}%)`;
        trajStatus.style.color = '#ef4444';
        trajDelta.textContent = `${diff}% vs previous`;
        trajDelta.style.backgroundColor = 'rgba(239, 68, 68, 0.15)';
        trajDelta.style.color = '#f87171';
        trajDesc.textContent = `Early warning: Your latest score (${last}%) dropped by ${Math.abs(diff)}% compared to your previous assessment (${prev}%). Review weak subjects and allocate targeted revision time.`;
      } else {
        trajIcon.textContent = '⚖️';
        trajStatus.textContent = `Steady / Plateauing Performance Trend (${diff >= 0 ? '+' : ''}${diff}%)`;
        trajStatus.style.color = '#3b82f6';
        trajDelta.textContent = `${diff >= 0 ? '+' : ''}${diff}% vs previous`;
        trajDelta.style.backgroundColor = 'rgba(59, 130, 246, 0.15)';
        trajDelta.style.color = '#60a5fa';
        trajDesc.textContent = `Your scores are holding steady around ~${last}%. To break through to higher grade tiers (Grade A/85%+), focus on active recall and problem-solving practice.`;
      }
    }

    // List of Exam Records
    history.forEach((rec, idx) => {
      const item = document.createElement('div');
      item.className = 'exam-record-item';
      item.innerHTML = `
        <div>
          <div class="exam-rec-title">${rec.title}</div>
          <div class="exam-rec-meta">📅 ${rec.date} • Total: ${rec.total_obtained} / ${rec.total_max} marks</div>
        </div>
        <div class="exam-rec-score">${rec.percentage}%</div>
      `;
      examRecordsList.prepend(item);
    });

    renderTrajectoryChart(history);
  }

  function renderTrajectoryChart(history) {
    const colors = getChartColors();
    if (history.length === 0) {
      trajectoryChart.innerHTML = `<text x="250" y="110" text-anchor="middle" fill="${colors.empty}">No exam records available to plot</text>`;
      return;
    }

    const w = 500;
    const h = 220;
    const padding = 40;

    const points = history.map((item, idx) => {
      const x = padding + (idx / Math.max(1, history.length - 1)) * (w - 2 * padding);
      // y axis range: 40% to 100%
      const y = h - padding - ((item.percentage - 40) / 60) * (h - 2 * padding);
      return { x, y, score: item.percentage, title: item.title };
    });

    let pathD = `M ${points[0].x} ${points[0].y}`;
    for (let i = 1; i < points.length; i++) {
      pathD += ` L ${points[i].x} ${points[i].y}`;
    }

    let circlesSvg = points.map(p => `
      <circle cx="${p.x}" cy="${p.y}" r="5" fill="${colors.point}" stroke="${colors.stroke}" stroke-width="2"/>
      <text x="${p.x}" y="${p.y - 10}" text-anchor="middle" fill="${colors.label}" font-size="11" font-weight="700">${p.score}%</text>
    `).join('');

    let gridLinesSvg = [50, 70, 90].map(val => {
      const y = h - padding - ((val - 40) / 60) * (h - 2 * padding);
      return `
        <line x1="${padding}" y1="${y}" x2="${w - padding}" y2="${y}" stroke="${colors.grid}" stroke-dasharray="3,3"/>
        <text x="${padding - 8}" y="${y + 4}" text-anchor="end" fill="${colors.axis}" font-size="9">${val}%</text>
      `;
    }).join('');

    trajectoryChart.innerHTML = `
      ${gridLinesSvg}
      <path d="${pathD}" fill="none" stroke="${colors.line}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      ${circlesSvg}
    `;
  }

  // Modal Handlers
  btnOpenNewExamModal.addEventListener('click', () => {
    examModal.style.display = 'flex';
    document.getElementById('examDate').valueAsDate = new Date();
    modalSubjectsContainer.innerHTML = '';
    addModalSubjectRow('Mathematics', 65, 100);
    addModalSubjectRow('Data Structures', 70, 100);
    addModalSubjectRow('DBMS', 80, 100);
  });

  function addModalSubjectRow(name = '', marks = 75, max = 100) {
    const row = document.createElement('div');
    row.className = 'modal-subject-row';
    row.innerHTML = `
      <input type="text" class="m-sub-name" value="${name}" placeholder="Subject name" required>
      <input type="number" class="m-sub-marks" value="${marks}" placeholder="Marks" min="0" max="${max}" required>
      <input type="number" class="m-sub-max" value="${max}" placeholder="Max" min="1" max="500" required>
      <button type="button" class="btn-remove-row" style="color:#ef4444;">&times;</button>
    `;
    row.querySelector('.btn-remove-row').addEventListener('click', () => row.remove());
    modalSubjectsContainer.appendChild(row);
  }

  btnAddModalSubject.addEventListener('click', () => addModalSubjectRow('', 70, 100));

  function closeModal() {
    examModal.style.display = 'none';
  }

  btnCloseModal.addEventListener('click', closeModal);
  btnCancelModal.addEventListener('click', closeModal);

  modalExamForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const title = document.getElementById('examTitle').value.trim();
    const date = document.getElementById('examDate').value;
    const rows = modalSubjectsContainer.querySelectorAll('.modal-subject-row');

    let totalObt = 0;
    let totalMax = 0;
    rows.forEach(r => {
      totalObt += parseFloat(r.querySelector('.m-sub-marks').value) || 0;
      totalMax += parseFloat(r.querySelector('.m-sub-max').value) || 100;
    });

    const pct = totalMax > 0 ? roundTo1((totalObt / totalMax) * 100) : 0;
    const history = getExamHistory();
    history.push({
      title: title,
      date: date,
      percentage: pct,
      total_obtained: roundTo1(totalObt),
      total_max: roundTo1(totalMax)
    });

    saveExamHistory(history);
    closeModal();
    renderHistoryTab();
    showToast(`Saved result for "${title}" (${pct}%)!`);
  });

  btnClearExamHistory.addEventListener('click', () => {
    if (confirm('Clear all logged exam trajectory history?')) {
      localStorage.removeItem('edupulse_exam_history');
      saveExamHistory([]);
      clearTrajectoryDisplay();
      showToast('Exam history cleared.');
    }
  });


  // =========================================================================
  // TAB 3: BEHAVIORAL ML PREDICTOR
  // =========================================================================
  const presetsGrid = document.getElementById('presetsGrid');
  const valScore = document.getElementById('valScore');
  const gaugeFill = document.getElementById('gaugeFill');
  const tierPill = document.getElementById('tierPill');
  const riskAlertBox = document.getElementById('riskAlertBox');
  const riskBadge = document.getElementById('riskBadge');
  const riskPriority = document.getElementById('riskPriority');
  const boostAttendance = document.getElementById('boostAttendance');
  const boostStudy = document.getElementById('boostStudy');
  const boostAssignments = document.getElementById('boostAssignments');
  const recsList = document.getElementById('recsList');

  const sliders = [
    { input: 'inpStudyHours', badge: 'valStudyHours', unit: ' hrs', precision: 1 },
    { input: 'inpAttendance', badge: 'valAttendance', unit: '%', precision: 0 },
    { input: 'inpAssignments', badge: 'valAssignments', unit: '%', precision: 0 },
    { input: 'inpOnlineCourses', badge: 'valOnlineCourses', unit: ' modules', precision: 0 },
    { input: 'inpAge', badge: 'valAge', unit: ' yrs', precision: 0 },
  ];

  const selMotivation = document.getElementById('selMotivation');
  const selResources = document.getElementById('selResources');
  const selStress = document.getElementById('selStress');
  const selLearningStyle = document.getElementById('selLearningStyle');

  const switches = [
    { id: 'chkDiscussions', chip: 'chipDiscussions' },
    { id: 'chkEduTech', chip: 'chipEduTech' },
    { id: 'chkExtracurricular', chip: 'chipExtracurricular' },
    { id: 'chkInternet', chip: 'chipInternet' }
  ];

  let debounceTimer = null;

  sliders.forEach(s => {
    const el = document.getElementById(s.input);
    const badge = document.getElementById(s.badge);
    if (!el || !badge) return;
    el.addEventListener('input', () => {
      const val = parseFloat(el.value);
      badge.textContent = `${val.toFixed(s.precision)}${s.unit}`;
      triggerLivePrediction();
    });
  });

  [selMotivation, selResources, selStress, selLearningStyle].forEach(sel => {
    if (sel) sel.addEventListener('change', triggerLivePrediction);
  });

  switches.forEach(sw => {
    const chk = document.getElementById(sw.id);
    const chip = document.getElementById(sw.chip);
    if (!chk || !chip) return;
    chk.addEventListener('change', () => {
      chip.classList.toggle('active', chk.checked);
      triggerLivePrediction();
    });
  });

  function triggerLivePrediction() {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(runMlPrediction, 180);
  }

  async function loadPresets() {
    try {
      const res = await fetch('/api/presets');
      const data = await res.json();
      presetsGrid.innerHTML = '';

      data.presets.forEach((preset, idx) => {
        const chip = document.createElement('div');
        chip.className = `preset-chip ${idx === 1 ? 'active' : ''}`;
        chip.innerHTML = `
          <div class="preset-chip-title">${preset.title}</div>
          <div class="preset-chip-desc">${preset.description}</div>
        `;
        chip.addEventListener('click', () => {
          document.querySelectorAll('.preset-chip').forEach(c => c.classList.remove('active'));
          chip.classList.add('active');
          applyPresetData(preset.data);
        });
        presetsGrid.appendChild(chip);
      });
    } catch (e) {
      console.warn('Could not load presets:', e);
    }
  }

  function applyPresetData(data) {
    document.getElementById('inpStudyHours').value = data.StudyHours;
    document.getElementById('valStudyHours').textContent = `${data.StudyHours} hrs`;

    document.getElementById('inpAttendance').value = data.Attendance;
    document.getElementById('valAttendance').textContent = `${data.Attendance}%`;

    document.getElementById('inpAssignments').value = data.AssignmentCompletion;
    document.getElementById('valAssignments').textContent = `${data.AssignmentCompletion}%`;

    document.getElementById('inpOnlineCourses').value = data.OnlineCourses;
    document.getElementById('valOnlineCourses').textContent = `${data.OnlineCourses} modules`;

    document.getElementById('inpAge').value = data.Age;
    document.getElementById('valAge').textContent = `${data.Age} yrs`;

    selMotivation.value = data.Motivation;
    selResources.value = data.Resources;
    selStress.value = data.StressLevel;
    selLearningStyle.value = data.LearningStyle;

    setSwitch('chkDiscussions', 'chipDiscussions', data.Discussions === 1);
    setSwitch('chkEduTech', 'chipEduTech', data.EduTech === 1);
    setSwitch('chkExtracurricular', 'chipExtracurricular', data.Extracurricular === 1);
    setSwitch('chkInternet', 'chipInternet', data.Internet === 1);

    runMlPrediction();
  }

  function setSwitch(chkId, chipId, val) {
    const chk = document.getElementById(chkId);
    const chip = document.getElementById(chipId);
    if (chk && chip) {
      chk.checked = val;
      chip.classList.toggle('active', val);
    }
  }

  async function runMlPrediction() {
    const payload = {
      StudyHours: parseFloat(document.getElementById('inpStudyHours').value),
      Attendance: parseFloat(document.getElementById('inpAttendance').value),
      Resources: parseInt(selResources.value),
      Extracurricular: document.getElementById('chkExtracurricular').checked ? 1 : 0,
      Motivation: parseInt(selMotivation.value),
      Internet: document.getElementById('chkInternet').checked ? 1 : 0,
      Gender: 0,
      Age: parseInt(document.getElementById('inpAge').value),
      LearningStyle: parseInt(selLearningStyle.value),
      OnlineCourses: parseFloat(document.getElementById('inpOnlineCourses').value),
      Discussions: document.getElementById('chkDiscussions').checked ? 1 : 0,
      AssignmentCompletion: parseFloat(document.getElementById('inpAssignments').value),
      EduTech: document.getElementById('chkEduTech').checked ? 1 : 0,
      StressLevel: parseInt(selStress.value)
    };

    try {
      const res = await fetch('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      renderMlResults(data);
    } catch (e) {
      console.error('Prediction failed:', e);
    }
  }

  function renderMlResults(data) {
    const score = data.predicted_score;
    valScore.textContent = score.toFixed(1);

    const circumference = 326.7;
    const offset = circumference - (score / 100) * circumference;
    gaugeFill.style.strokeDashoffset = offset;

    let strokeColor = '#10b981';
    if (score < 55) strokeColor = '#ef4444';
    else if (score < 70) strokeColor = '#f59e0b';
    else if (score < 85) strokeColor = '#3b82f6';
    gaugeFill.style.stroke = strokeColor;

    tierPill.textContent = `${data.tier.name} — ${data.tier.status}`;
    tierPill.style.color = strokeColor;
    tierPill.style.borderColor = strokeColor;

    const r = data.risk;
    riskBadge.textContent = r.risk_level;
    riskBadge.style.color = r.badge_color;
    riskPriority.textContent = r.priority;
    riskAlertBox.style.borderColor = r.badge_color;
    riskAlertBox.style.backgroundColor = `${r.badge_color}18`;

    boostAttendance.textContent = `+${data.what_if.attendance_boost} pts`;
    boostStudy.textContent = `+${data.what_if.study_boost} pts`;
    boostAssignments.textContent = `+${data.what_if.assignment_boost} pts`;

    recsList.innerHTML = '';
    data.recommendations.forEach((rec, i) => {
      const card = document.createElement('div');
      card.className = 'rec-card';
      card.innerHTML = `
        <div class="rec-cat">${i + 1}. ${rec.category}</div>
        <div class="rec-action">${rec.action}</div>
        <div class="rec-rationale">💡 <strong>Why:</strong> ${rec.rationale}</div>
      `;
      recsList.appendChild(card);
    });
  }


  // =========================================================================
  // TAB 4: CURATED YOUTUBE CHANNELS & NOTES DIRECTORY
  // =========================================================================
  const resourceFilterButtons = document.getElementById('resourceFilterButtons');
  const resourceDirectoryGrid = document.getElementById('resourceDirectoryGrid');
  let loadedResourceDB = null;

  async function loadResourceDirectory() {
    if (loadedResourceDB) return;
    try {
      const res = await fetch('/api/subject-resources');
      const data = await res.json();
      loadedResourceDB = data.categories;
      renderResourceFilters();
      renderResourceGrid('all');
    } catch (e) {
      console.error('Failed to load resources:', e);
    }
  }

  function renderResourceFilters() {
    resourceFilterButtons.innerHTML = `
      <button class="filter-btn active" data-filter="all">All Subjects</button>
      <button class="filter-btn" data-filter="mathematics">📐 Mathematics & Calculus</button>
      <button class="filter-btn" data-filter="dsa">⚡ Data Structures & Algorithms</button>
      <button class="filter-btn" data-filter="dbms">🗄️ DBMS & SQL</button>
      <button class="filter-btn" data-filter="ml_ai">🤖 Machine Learning & AI</button>
      <button class="filter-btn" data-filter="os_networks">🖥️ OS & Networks</button>
    `;

    resourceFilterButtons.querySelectorAll('.filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        resourceFilterButtons.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        renderResourceGrid(btn.dataset.filter);
      });
    });
  }

  function renderResourceGrid(filterKey) {
    if (!loadedResourceDB) return;
    resourceDirectoryGrid.innerHTML = '';

    for (const [key, category] of Object.entries(loadedResourceDB)) {
      if (filterKey !== 'all' && filterKey !== key) continue;

      const card = document.createElement('div');
      card.className = 'res-category-card';

      const channelsHtml = category.youtube_channels.map(yt => `
        <div class="yt-channel-card">
          <div class="yt-card-head">
            <a href="${yt.url}" target="_blank" rel="noopener" class="yt-card-name">▶ ${yt.name}</a>
            <span class="panel-badge">${yt.badge}</span>
          </div>
          <div class="yt-card-focus">${yt.focus}</div>
          <div class="yt-card-playlist">📌 <strong>Top Playlist:</strong> ${yt.recommended_playlist}</div>
        </div>
      `).join('');

      const notesHtml = category.notes_and_cheatsheets.map(n => `
        <div class="notes-card-item">
          <a href="${n.url}" target="_blank" rel="noopener" class="notes-item-title">📄 ${n.title}</a>
          <div class="notes-item-desc">${n.desc}</div>
        </div>
      `).join('');

      card.innerHTML = `
        <div class="res-card-header">
          <span style="font-size:1.4rem;">${category.icon}</span>
          <div class="res-card-title">${category.name}</div>
        </div>
        <div>
          <div class="res-section-subhead">Top Curated YouTube Channels & Playlists:</div>
          <div>${channelsHtml}</div>
        </div>
        <div>
          <div class="res-section-subhead">High-Yield Revision Notes & Cheat Sheets:</div>
          <div class="notes-card-list">${notesHtml}</div>
        </div>
      `;
      resourceDirectoryGrid.appendChild(card);
    }
  }


  // Helpers
  function roundTo1(val) {
    return Math.round(val * 10) / 10;
  }

  function showToast(msg) {
    const toast = document.getElementById('toast');
    toast.textContent = msg;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 3200);
  }

  // Initial Load
  renderSubjectInputRows(DEFAULT_SUBJECTS);
  runSubjectGapAnalysis();
  loadPresets().then(() => runMlPrediction());
});
