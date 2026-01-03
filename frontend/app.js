document.addEventListener('DOMContentLoaded', ()=>{
  const form = document.getElementById('planForm');
  const methodRadios = Array.from(document.querySelectorAll('input[name="method"]'));
  const lumpsumFields = document.getElementById('lumpsumFields');
  const sipFields = document.getElementById('sipFields');
  const incrementLabel = document.getElementById('incrementLabel');
  const status = document.getElementById('status');
  const result = document.getElementById('result');

  function updateMethodFields(){
    const method = document.querySelector('input[name="method"]:checked').value;
    if(method === 'LUMPSUM'){
      lumpsumFields.classList.remove('hidden');
      sipFields.classList.add('hidden');
      incrementLabel.classList.add('hidden');
    } else if(method === 'FIXEDSIP'){
      lumpsumFields.classList.add('hidden');
      sipFields.classList.remove('hidden');
      incrementLabel.classList.add('hidden');
    } else { // STEPUPSIP
      lumpsumFields.classList.add('hidden');
      sipFields.classList.remove('hidden');
      incrementLabel.classList.remove('hidden');
    }
  }

  methodRadios.forEach(r=>r.addEventListener('change', updateMethodFields));
  updateMethodFields();

  function showStatus(text, isError){
    status.textContent = text;
    status.style.color = isError ? 'crimson' : '';
  }

  function renderResult(data){
    result.classList.remove('hidden');
    status.classList.add('hidden');

    let html = '';
    html += `<div class="section-title">Summary</div>`;
    html += `<div class="grid"><div>Generated: ${data.generated_at || ''}</div><div>Horizon: ${data.horizon_years} years</div></div>`;
    html += `<div class="grid"><div>Method: ${data.investment_method}</div><div>Risk: ${data.risk_profile}</div></div>`;
    html += `<div class="section-title">Allocation</div>`;
    html += `<table><thead><tr><th>Asset</th><th>%</th><th>Allocated</th><th>Projected</th><th>Gain</th></tr></thead><tbody>`;
    for(const [asset, p] of Object.entries(data.projections || {})){
      html += `<tr><td>${asset.replace('_',' ')}</td><td>${data.allocation_percentages[asset] || ''}%</td>`+
              `<td>₹${Number(p.allocated).toLocaleString(undefined,{maximumFractionDigits:2})}</td>`+
              `<td>₹${Number(p.projected).toLocaleString(undefined,{maximumFractionDigits:2})}</td>`+
              `<td>₹${Number(p.gain).toLocaleString(undefined,{maximumFractionDigits:2})}</td></tr>`;
    }
    html += `</tbody></table>`;

    html += `<div class="section-title">Totals</div>`;
    html += `<div class="grid"><div>Total Invested: ₹${Number(data.total_invested).toLocaleString(undefined,{maximumFractionDigits:2})}</div>`+
            `<div>Total Projected: ₹${Number(data.total_projected).toLocaleString(undefined,{maximumFractionDigits:2})}</div></div>`;
    html += `<div class="grid"><div>Estimated Gain: ₹${Number(data.estimated_gain).toLocaleString(undefined,{maximumFractionDigits:2})}</div><div></div></div>`;

        // Charts (allocation + projections)
        html += `<div class="section-title">Charts</div>`;
        html += `<div class="grid"><div><canvas id="allocationChart"></canvas></div><div><canvas id="projectionChart"></canvas></div></div>`;

    // Market snapshot (if present)
    if(data.market_data){
      html += `<div class="section-title">Market Snapshot</div>`;
      const md = data.market_data;
      if(md.nse && md.nse.status === 'live'){
        html += `<div><strong>NSE Indices</strong></div>`;
        for(const [k,v] of Object.entries(md.nse.indices || {})){
          html += `<div>${k}: ₹${v.price} (${v.change>=0?'+':''}${v.change})</div>`;
        }
      }
      if(md.bse && md.bse.status === 'live'){
        html += `<div style="margin-top:8px"><strong>BSE Indices</strong></div>`;
        for(const [k,v] of Object.entries(md.bse.indices || {})){
          html += `<div>${k}: ₹${v.price} (${v.change>=0?'+':''}${v.change})</div>`;
        }
      }
    }

    result.innerHTML = html;

    // Render charts using Chart.js (if available)
    try{
      // destroy previous charts if present
      if(window.allocationChart) window.allocationChart.destroy();
      if(window.projectionChart) window.projectionChart.destroy();

      const colors = ['#2b6ef6','#0b5ed7','#f59e0b','#10b981','#ef4444','#8b5cf6'];

      // Allocation doughnut
      const allocLabels = Object.keys(data.allocation_percentages || {});
      const allocValues = allocLabels.map(k => Number(data.allocation_percentages[k]));
      const allocCtx = document.getElementById('allocationChart').getContext('2d');
      window.allocationChart = new Chart(allocCtx, {
        type: 'doughnut',
        data: {
          labels: allocLabels.map(l => l.replace('_',' ')),
          datasets: [{ data: allocValues, backgroundColor: colors.slice(0, allocValues.length) }]
        },
        options: { responsive: true, maintainAspectRatio: false }
      });

      // Projection bar chart
      const projLabels = Object.keys(data.projections || {});
      const projValues = projLabels.map(k => Number((data.projections[k].projected || 0)));
      const projCtx = document.getElementById('projectionChart').getContext('2d');
      window.projectionChart = new Chart(projCtx, {
        type: 'bar',
        data: {
          labels: projLabels.map(l => l.replace('_',' ')),
          datasets: [{ label: 'Projected Value', data: projValues, backgroundColor: colors.slice(0, projValues.length) }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          scales: {
            y: { beginAtZero: true, ticks: { callback: function(value){ return '₹' + value.toLocaleString(); } } }
          }
        }
      });
    }catch(e){
      // Chart rendering failed (Chart.js possibly missing); ignore silently
      console.warn('Chart render error', e);
    }
  }

  form.addEventListener('submit', async (ev)=>{
    ev.preventDefault();
    result.classList.add('hidden');
    status.classList.remove('hidden');
    showStatus('Requesting plan — please wait...');

    const years = Number(document.getElementById('years').value) || 1;
    const risk_profile = document.getElementById('risk_profile').value;
    const method = document.querySelector('input[name="method"]:checked').value;

    const payload = { years, risk_profile, details: { method } };
    if(method === 'LUMPSUM'){
      payload.details.amount = Number(document.getElementById('amount').value) || 0;
    } else {
      payload.details.monthly_investment = Number(document.getElementById('monthly_investment').value) || 0;
      if(method === 'STEPUPSIP'){
        const inc = Number(document.getElementById('annual_increment_percent').value) || 0;
        payload.details.annual_increment_percent = inc;
      }
    }

    try{
      const res = await fetch('/plan', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify(payload)
      });

      if(!res.ok){
        const err = await res.json().catch(()=>({error:res.statusText}));
        showStatus('Error: ' + (err.error || res.statusText), true);
        return;
      }

      const data = await res.json();
      renderResult(data);
    }catch(e){
      showStatus('Request failed — is the backend running? ' + e.message, true);
    }
  });
});
