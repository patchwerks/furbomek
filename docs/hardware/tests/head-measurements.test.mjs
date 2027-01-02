import assert from 'node:assert/strict'
import test from 'node:test'
import hardware from '../hardware.json' with { type: 'json' }
import firmware from '../firmware.json' with { type: 'json' }
import record from '../head-measurements.json' with { type: 'json' }

// Issue 63 storage contract. A missing field loses a question. Only null means unanswered.
const fields = {
  unpowered: {
    observed: ['lead_a_trace', 'lead_b_trace', 'pair_termination', 'holder_and_wire_condition',
      'cell_chemistry', 'cell_arrangement', 'holder_polarity'],
  },
  isolated_load: {
    observed: ['polarity', 'waveform', 'hardest_cam_position', 'stopping_behavior'],
    V: ['loaded_supply_v', 'differential_output_v'],
    A: ['startup_peak_a', 'running_current_a', 'hardest_cam_current_a'],
    ms: ['startup_duration_ms', 'cycle_duration_ms', 'stopping_time_ms'],
    s: ['trial_duration_s'],
    '%': ['duty_percent'],
    '°C': ['ambient_temperature_c', 'peak_temperature_c'],
  },
  mounting: {
    observed: ['datum_and_deck_profile', 'attachment_hole_pattern', 'mockup_fit', 'balance'],
    mm: ['usable_deck_width_mm', 'usable_deck_depth_mm', 'overhead_clearance_mm',
      'hole_diameter_mm', 'hole_spacing_mm', 'pack_width_mm', 'pack_depth_mm', 'pack_height_mm',
      'cell_removal_clearance_mm', 'connector_access_mm', 'cutoff_access_mm', 'cable_sweep_clearance_mm',
      'leg_joint_sweep_clearance_mm', 'head_sweep_clearance_mm', 'rf_antenna_clearance_mm', 'esp_antenna_clearance_mm'],
    g: ['loaded_pack_mass_g', 'added_mass_g', 'payload_limit_g', 'load_margin_g'],
  },
}

function checkDate(date) {
  assert.match(date, /^\d{4}-\d{2}-\d{2}$/)
  assert.equal(new Date(date).toISOString().slice(0, 10), date)
}

function checkEntry(name, entry, unit) {
  if (entry === null) return
  checkDate(entry.date)
  assert.ok(entry.date <= record.updated_on, name)
  for (const key of ['source', 'method', 'conditions', 'failure_limits']) {
    assert.match(entry[key], /\S/, name + ' requires ' + key)
    assert.doesNotMatch(entry[key].trim(), /^(unknown|TBD|N\/A)$/i, name + ' requires ' + key)
  }
  assert.ok(![record.owner_report.source, record.reference_only.source].includes(entry.source), name + ' needs fresh evidence')
  if (['waveform', 'startup_peak_a', 'startup_duration_ms'].includes(name)) {
    for (const key of ['sample_rate_hz', 'bandwidth_hz']) {
      const hz = entry.capture?.[key]
      assert.ok(Number.isFinite(hz) && hz > 0, name + ' requires ' + key)
    }
  }
  if (unit === 'observed') {
    assert.equal(entry.status, 'observed', name)
    assert.match(entry.value, /\S/, name)
    assert.doesNotMatch(entry.value.trim(), /^(unknown|TBD|N\/A)$/i, name)
    assert.match(entry.uncertainty, /\S/, name)
    return
  }
  assert.equal(entry.status, 'measured', name)
  assert.equal(entry.unit, unit, name + ' unit')
  assert.ok(Number.isFinite(entry.value), name + ' value')
  assert.ok(Number.isFinite(entry.uncertainty) && entry.uncertainty >= 0, name + ' uncertainty')
  assert.ok(Array.isArray(entry.range) && entry.range.length === 2 && entry.range.every(Number.isFinite), name + ' range')
  const [low, high] = entry.range
  assert.ok(low < high && low <= entry.value && entry.value <= high, name + ' outside range')
  if (unit === '%') assert.ok(entry.value >= 0 && entry.value <= 100, name)
  if (unit === 'ms' || unit === 's') assert.ok(entry.value >= 0, name)
}

function checkIntake({ unpowered, isolated_load, mounting, handoff }) {
  const { setup, ...load } = isolated_load
  for (const [group, entries] of Object.entries({ unpowered, isolated_load: load, mounting })) {
    assert.deepEqual(Object.keys(entries).sort(), Object.values(fields[group]).flat().sort(), group)
    for (const [unit, names] of Object.entries(fields[group])) {
      for (const name of names) checkEntry(name, entries[name], unit)
    }
  }
  const end = unpowered.pair_termination?.value
  if (end !== undefined) {
    assert.ok(unpowered.lead_a_trace && unpowered.lead_b_trace, 'trace both leads')
    assert.ok(['motor', 'electronics', 'other', 'incompatible_motor'].includes(end), 'termination')
  }
  const stop = end !== undefined && end !== 'motor'
  assert.deepEqual(handoff, {
    status: 'incomplete',
    direct_drive_compatible: stop ? false : null,
    next: stop ? 'stop_and_reassess_10' : 'hold',
  }, 'direct-drive handoff')

  checkStartup(load)
  if (setup !== null || Object.values(load).some(entry => entry !== null)) {
    assert.deepEqual(setup, { chassis_isolated: true, forced_stall: false }, 'isolated setup')
    assert.ok(Object.values(unpowered).every(entry => entry !== null), 'unpowered inspection first')
    assert.equal(end, 'motor', 'stop before direct-drive load tests')
  }
}

function checkStartup(load) {
  const peak = load.startup_peak_a
  const duration = load.startup_duration_ms
  assert.equal(peak === null, duration === null, 'peak and duration belong together')
  if (peak !== null) {
    for (const key of ['date', 'source', 'conditions', 'capture']) {
      assert.deepEqual(peak[key], duration[key], 'startup capture mismatch: ' + key)
    }
  }
}

test('owner observations and inferred bottom dimensions retain their original evidence classes', () => {
  const { recorded_on, active_head_conductors, supply, movement } = hardware.head.owner_clarification
  assert.deepEqual(record.owner_report, {
    source: 'docs/hardware/hardware.json#/head/owner_clarification',
    recorded_on, active_head_conductors, supply, movement,
  })
  assert.deepEqual(record.reference_only, {
    source: 'docs/hardware/hardware.json#/robot/chassis_reference_geometry',
    status: 'reference/inferred',
    bottom_outline_mm: hardware.robot.chassis_reference_geometry.derived_outline_mm,
  })
})

test('the stage 3 record retains every unresolved question and cannot grant direct drive', () => {
  assert.deepEqual(Object.keys(record).sort(), [
    'handoff', 'isolated_load', 'issue', 'mounting', 'owner_report', 'reference_only',
    'schema_version', 'unpowered', 'updated_on',
  ])
  assert.equal(record.schema_version, 1)
  assert.equal(hardware.head.measurement_record, 'docs/hardware/head-measurements.json')
  assert.equal(firmware.head_integration_plan.measurement_record, hardware.head.measurement_record)
  assert.equal(record.issue, 'https://github.com/patchwerks/furbomek/issues/63')
  checkDate(record.updated_on)
  checkPublished(record)
  if (hardware.head.electrical_interface_measured) {
    assert.ok(Object.values(record.isolated_load).every(entry => entry !== null), 'incomplete electrical evidence')
  }
})

function checkPublished(candidate) {
  checkIntake(candidate)
  for (const section of [candidate.unpowered, candidate.isolated_load, candidate.mounting]) {
    for (const entry of Object.values(section)) {
      if (entry?.source) assert.doesNotMatch(entry.source, /synthetic|fixture/i, 'synthetic source in record')
    }
  }
}

const blank = {
  unpowered: blankSection(record.unpowered),
  isolated_load: blankSection(record.isolated_load),
  mounting: blankSection(record.mounting),
  handoff: { status: 'incomplete', direct_drive_compatible: null, next: 'hold' },
}

function blankSection(entries) {
  return Object.fromEntries(Object.keys(entries).map(key => [key, null]))
}
const contact = {
  status: 'measured', date: '2027-01-01', source: 'synthetic gauge check', method: 'gap gauge',
  conditions: 'inert fixture', failure_limits: 'contact', value: 0, unit: 'mm', range: [0, 1], uncertainty: 0.1,
}

test('a measured zero clearance is distinct from an unanswered or omitted measurement', () => {
  const mounting = { ...blank.mounting, connector_access_mm: contact }
  checkIntake({ ...blank, mounting })
  assert.throws(() => checkPublished({ ...blank, mounting }), /synthetic source/)
  const incomplete = Object.fromEntries(Object.entries(mounting).filter(([name]) => name !== 'connector_access_mm'))
  assert.throws(() => checkIntake({ ...blank, mounting: incomplete }), /mounting/)
})

test('a number without measurement evidence cannot become usable deck space', () => {
  for (const [change, reason] of [
    [{ status: 'reference/inferred' }, /usable_deck_width_mm/],
    [{ source: record.reference_only.source }, /fresh evidence/], [{ source: 'TBD' }, /source/],
    [{ method: ' ' }, /method/], [{ conditions: '' }, /conditions/], [{ failure_limits: '' }, /failure_limits/],
    [{ value: null }, /value/], [{ value: '0' }, /value/], [{ unit: 'cm' }, /unit/],
    [{ range: [1, 2] }, /outside range/], [{ uncertainty: -1 }, /uncertainty/],
  ]) {
    const mounting = { ...blank.mounting, usable_deck_width_mm: { ...contact, ...change } }
    assert.throws(() => checkIntake({ ...blank, mounting }), reason)
  }
})

test('electronics on the pair require a documented stop and separate issue 10 review', () => {
  const trace = {
    status: 'observed', date: '2027-01-01', method: 'visual trace', source: 'synthetic diagram',
    conditions: 'isolated', uncertainty: 'visible ends only', failure_limits: 'obscured path',
  }
  const unpowered = {
    ...blank.unpowered, lead_a_trace: { ...trace, value: 'terminal A' },
    lead_b_trace: { ...trace, value: 'terminal B' }, pair_termination: { ...trace, value: 'electronics' },
  }
  const handoff = { status: 'incomplete', direct_drive_compatible: false, next: 'stop_and_reassess_10' }
  checkIntake({ ...blank, unpowered, handoff })
  const inspected = Object.fromEntries(Object.entries(unpowered).map(([name, entry]) => [
    name, entry ?? { ...trace, value: 'fixture' },
  ]))
  const setup = { chassis_isolated: true, forced_stall: false }
  const trial = { ...blank, unpowered: inspected, handoff, isolated_load: { ...blank.isolated_load, setup } }
  assert.throws(() => checkIntake(trial), /stop before direct-drive load tests/)
  checkIntake({
    ...trial,
    unpowered: { ...inspected, pair_termination: { ...trace, value: 'motor' } },
    handoff: { status: 'incomplete', direct_drive_compatible: null, next: 'hold' },
  })
  const hold = { status: 'incomplete', direct_drive_compatible: null, next: 'hold' }
  assert.throws(() => checkIntake({ ...blank, unpowered, handoff: hold }), /direct-drive handoff/)
  assert.throws(() => checkIntake({ ...blank, handoff: { ...blank.handoff, direct_drive_compatible: true } }), /direct-drive handoff/)
})

test('isolated load entries require the prior trace, a controlled setup and time-resolved peak data', () => {
  const setup = { chassis_isolated: true, forced_stall: false }
  const peak = { ...contact, unit: 'A', method: 'synthetic trace', capture: { sample_rate_hz: 1000, bandwidth_hz: 200 } }
  const duration = { ...peak, unit: 'ms', value: 1 }
  const isolated_load = { ...blank.isolated_load, setup, startup_peak_a: peak, startup_duration_ms: duration }
  const unpowered = { ...blank.unpowered, cell_arrangement: null }
  assert.throws(() => checkIntake({ ...blank, unpowered, isolated_load }), /unpowered inspection first/)
  for (const unsafe of [{ ...setup, forced_stall: true }, { ...setup, chassis_isolated: false }, null]) {
    assert.throws(() => checkIntake({ ...blank, isolated_load: { ...isolated_load, setup: unsafe } }), /isolated setup/)
  }
  assert.throws(() => checkStartup({ ...isolated_load, startup_duration_ms: null }), /peak and duration/)
  const unrelated = { ...duration, source: 'different trial' }
  assert.throws(() => checkStartup({ ...isolated_load, startup_duration_ms: unrelated }), /capture mismatch/)
  const meter = { ...peak, capture: null }
  assert.throws(() => checkIntake({ ...blank, isolated_load: { ...isolated_load, startup_peak_a: meter } }), /sample_rate_hz/)
  assert.throws(() => checkIntake({ ...blank, isolated_load: { ...isolated_load, waveform: meter } }), /waveform requires sample_rate_hz/)
})
