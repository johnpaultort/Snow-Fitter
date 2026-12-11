// SKI BINDING LOGIC
function skiBindingsHTML() {
  return `
  <div class="tool-page page">

  <h2 class="tool-title">SKI BINDING RECOMMENDER</h2>
  
  <p class="tool-desc">
    Find bindings that match your current DIN setting,
    boot compatibility, ski width, and skiing style.
  </p>
  
  <div class="form-group">
    <label class="form-label" for="bind-din">
      Your DIN Setting
    </label>

    <input
     type="number" 
     class="form-input" 
     id="bind-din" 
     placeholder="e.g. 6.0" 
     step="0.25" 
     min="0.75" 
     max="18" 
    />
    
    <div class="form-hint">
      Use the DIN Calculator if you don't know yours.
    </div>
  </div>

  <div class="form-group">
    <div class="form-label">Skiing Style</div>

    <div class="radio-grid">
      ${radioOpt('bind-style','all-mountain','All Mountain')}
      ${radioOpt('bind-style','freeride','Freeride')}
      ${radioOpt('bind-style','carving','Carving')}
      ${radioOpt('bind-style','park','Park')}
      ${radioOpt('bind-style','tour','Touring')}
    </div>
  </div>

  <div class="form-group">
    <div class="form-label">
      What types of boots do you have?
    </div>

    <div class="radio-grid">
      ${radioOpt('bind-type', 'alpine', 'Alpine (ISO 5355)')}
      ${radioOpt('bind-type', 'gw', 'GripWalk (ISO 23223)')}
      ${radioOpt('bind-type', 'touring', 'Touring (ISO 9523)')}
    </div>

    <div class="form-hint">
      Check the sole of your ski boot for its compatability standard.
    </div>
  </div>

  <div class="form-group">
    <label class="form-label" for="bind-width">
      What is your ski waist width?
    </label>

    <input
      type="number"
      class="form-input"
      id="bind-width"
      placeholder="e.g. 101"
      min="60"
      max="150"
      step="1"
    />

    <div class="form-hint">
      Enter the width underfoot in millimeters (mm).
    </div>
  </div>

  <div class="form-group">
    <div class="form-label">
      What matters most in a binding?
    </div>

    <div class="radio-grid">
      ${radioOpt('matter', 'light', 'Lightweight')}
      ${radioOpt('matter', 'dura', 'Durable')}
      ${radioOpt('matter', 'performance', 'Power Transfer')}
      ${radioOpt('matter', 'value', 'Price')}
      ${radioOpt('matter', 'balanced', 'Balanced')}
    </div>
  </div>

  <button class="btn ski" onclick="calcSkiBindings()">
    Find Bindings →
  </button>

  <div id="ski-bind-result"></div>

</div>`;
}
 

function calcSkiBindings() {

  // Collect customer inputs
  const din = parseFloat($('bind-din')?.value);
  const width = parseFloat($('bind-width')?.value);

  const style = document.querySelector(
    'input[name="bind-style"]:checked'
  )?.value;

  const bootType = document.querySelector(
    'input[name="bind-type"]:checked'
  )?.value;

  const preference = document.querySelector(
    'input[name="matter"]:checked'
  )?.value;

  const result = $('ski-bind-result');

  // Validate customer inputs
  if (
    !Number.isFinite(din) ||
    din < 0.75 ||
    din > 18 ||
    !Number.isFinite(width) ||
    width < 60 ||
    width > 150 ||
    !style ||
    !bootType ||
    !preference
  ) {
    result.innerHTML = `
      <div class="warning-box">
        Please fill in all fields with valid values.
      </div>
    `;
    return;
  }

  // Touring requires additional compatibility checks
  if (style === 'tour' || bootType === 'touring') {
    result.innerHTML = `
      <div class="warning-box">
        Touring combinations require individual boot,
        tech insert, and binding compatibility verification.
        Please consult a certified ski technician.
      </div>
    `;
    return;
  }

  // Filter compatible binding candidates
  const matched = (GEAR_DATA.ski_bindings || [])

    .filter(binding =>

      // Adult flat-mounted downhill bindings only
      binding.category === 'adult' &&
      binding.mounting_system === 'flat' &&

      // Verified DIN range
      Number.isFinite(binding.min_din) &&
      Number.isFinite(binding.max_din) &&
      din >= binding.min_din &&
      din <= binding.max_din &&

      // Boot sole compatibility
      binding.boot_compatibility?.includes(bootType)
    )

    .map(binding => {

      // Find the closest candidate brake width
      const brakeWidth = (binding.widths || [])
        .filter(brake =>
          Number.isFinite(brake) &&
          brake >= width &&
          brake <= width + 10
        )
        .sort((a, b) => a - b)[0];

      // Recommendation scoring
      let score = 0;

      // Skiing style match
      if (binding.style?.includes(style)) {
        score += 3;
      }

      // Customer preference match
      if (binding.traits?.includes(preference)) {
        score += 2;
      }

      return {
        ...binding,
        score,
        brakeWidth,
        recommendedSize: brakeWidth
          ? `${brakeWidth} mm brake candidate — verify fit`
          : null
      };
    })

    // Remove bindings without a candidate brake width
    .filter(binding => binding.brakeWidth !== undefined)

    // Rank the remaining bindings
    .sort((a, b) => {

      // Prioritize lowest price when requested
      if (preference === 'value') {
        return (
          Number(a.price) - Number(b.price) ||
          b.score - a.score
        );
      }

      // Otherwise prioritize recommendation score
      return (
        b.score - a.score ||
        Number(a.price) - Number(b.price)
      );
    });

  // Display a message when no bindings match
  if (matched.length === 0) {
    result.innerHTML = `
      <div class="warning-box">
        No binding candidates were found with the
        available specifications. Consult a certified
        ski technician. Do not change your DIN setting
        to obtain additional matches.
      </div>
    `;
    return;
  }

  // Display binding recommendations
  result.innerHTML = `
    <div class="result-card">

      <div class="result-header">

        <div
          class="result-icon"
          style="background:rgba(79,195,247,.15);">
          🔗
        </div>

        <div>
          <div class="result-title">
            Binding Candidates
          </div>

          <div class="result-sub">
            ${matched.length} preliminary matches |
            DIN ${din.toFixed(2)} |
            ${width} mm waist
          </div>
        </div>

      </div>

      <hr class="section-sep"/>

      ${renderProducts(matched, 'binding')}

    </div>

    <div class="warning-box">
      ⚠ These are preliminary product candidates,
      not certified compatibility approvals.
      A certified ski technician must verify the exact
      boot model, ski mounting system, brake clearance,
      release setting, and release testing before use.
    </div>
  `;
}


// SNOWBOARD BINDING LOGIC
function sbBindingsHTML() {
  return `<div class="tool-page page">
  <h2 class="tool-title">SNOWBOARD BINDING RECOMMENDER</h2>
  <p class="tool-desc">Find bindings that match your riding style and boot size.</p>
  
  <div class="form-group">
    <div class="form-label">Category</div>
    <div class="radio-grid">
      ${radioOpt('gender','mens',"Men's")}
      ${radioOpt('gender','womens',"Women's")}
      ${radioOpt('gender', 'youths', "Youth's")}
    </div>
  </div>

  <div class="form-group">
    <div class="form-label">Riding Style</div>
    <div class="radio-grid">
      ${radioOpt('sbbind-style','all-mountain','All Mountain')}
      ${radioOpt('sbbind-style','freeride','Freeride')}
      ${radioOpt('sbbind-style','park','Park')}
    </div>
  </div>

  <div class="form-group">
    <label class="form-label" for="sbbind-bootsize">Boot Size (US Men's)</label>
    <select class="form-select" id="sbbind-bootsize">
      <option value="">Select boot size</option>
      ${[6,6.5,7,7.5,8,8.5,9,9.5,10,10.5,11,11.5,12,12.5,13,14].map(s=>`<option value="${s}">${s}</option>`).join('')}
    </select>
  </div>

  <div class="form-group">
    <div class="form-label">Binding Preference</div>
    <div class="radio-grid">
      ${radioOpt('binding','traditional','Traditional 2 Strap')}
      ${radioOpt('binding','step-on','Step On')}
      ${radioOpt('binding', 'fase', 'FASE')}
      ${radioOpt('binding', 'supermatic', 'Supermatic')}
    </div>
  </div>

  <button class="btn snow" onclick="calcSbBindings()">Find Bindings →</button>
  <div id="sb-bind-result"></div>
</div>`;
}

function getBindingSize(binding, bootSize){
  if (!binding.sizes) return null;

  for (const s of binding.sizes) {
    const [min, max] = s.boot_sizes.split('-').map(Number);

    if (bootSize >= min && bootSize <= max) {
      return s.size;
    }
  }
  return null;
}
 
function calcSbBindings() {
  const gender = document.querySelector('input[name="gender"]:checked')?.value;
  const style = document.querySelector('input[name="sbbind-style"]:checked')?.value;
  const bootSize = parseFloat($('sbbind-bootsize')?.value);
  const bindingPref = document.querySelector('input[name="binding"]:checked')?.value;
  
  if (!gender || !style || !bootSize || !bindingPref) {
    $('sb-bind-result').innerHTML = 
      `<div class="warning-box">Please fill in all fields.</div>`; 
    return;
  }

  const matched = (GEAR_DATA.snowboard_bindings || [])
    .filter(binding => 
      binding.style.includes(style) &&
      binding.type === bindingPref &&
      binding.gender.includes(gender)
    )
    .map (binding => ({
      ...binding,
      recommendedSize: getBindingSize(binding, bootSize)
    }))
    .filter(binding => binding.recommendedSize);

  $('sb-bind-result').innerHTML = `
  <div class="result-card">
    <div class="result-header">
      <div class="result-icon" style="background:rgba(167,139,250,.15);">🔗</div>
      <div><div class="result-title">Binding Matches</div><div class="result-sub">Snowboard bindings</div></div>
    </div>
    <hr class="section-sep"/>
    ${renderProducts(matched, 'snowboard binding')}
  </div>
  `;
}