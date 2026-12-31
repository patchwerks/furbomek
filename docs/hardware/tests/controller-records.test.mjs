import assert from 'node:assert/strict'
import test from 'node:test'
import firmware from '../firmware.json' with { type: 'json' }
import hardware from '../hardware.json' with { type: 'json' }

test('the active controller pair matches the newest verified write to each board', () => {
  const { active_deployment: active, history } = firmware
  for (const board of /** @type {const} */ (['mega', 'remote'])) {
    const writes = history.filter(event => event.verified_write?.[board])
    const entry = writes[0]
    const image = entry?.verified_write?.[board]
    assert.ok(image, `missing verified ${board} write`)
    assert.ok(writes.every(event => event.date <= entry.date))
    assert.equal(active[`${board}_installed_on`], entry.date)
    assert.equal(active[`${board}_hex_sha256`], image.hex_sha256)
    assert.equal(active[`${board}_full_flash_sha256`], image.full_flash_sha256)
    assert.match(image.hex_sha256, /^[a-f0-9]{64}$/)
    assert.match(image.full_flash_sha256, /^[a-f0-9]{64}$/)
    assert.notEqual(image.hex_sha256, image.full_flash_sha256)
    assert.equal(active[`${board}_source_commit`], image.source_commit)
    assert.match(image.source_commit, /^[a-f0-9]{40}$/)
    assert.equal(active[`${board}_application_bytes`], image.application_bytes)
    assert.ok(image.application_bytes > 0 && image.application_bytes < (board === 'mega' ? 262144 : 32768))
  }
})

test('the physical handoff references the last verified pair without granting motion', () => {
  const handoff = hardware.current_control_state
  const active = firmware.active_deployment
  assert.equal(hardware.schema_version, 2)
  assert.equal(firmware.schema_version, 2)
  assert.equal(handoff.date, active.handoff_on)
  assert.equal(handoff.deployment, active.id)
  assert.ok(handoff.date >= active.mega_installed_on && handoff.date >= active.remote_installed_on)
  assert.equal(hardware.safety_qualification.live_motion_authorized, false)
  assert.equal(hardware.safety_qualification.operator_authorized_supervised_check, false)
  assert.equal(hardware.hermes_adapter.motion_enabled, false)
  assert.equal(active.live_state_verified, false)
  assert.notEqual(active.mega_hex_sha256, firmware.historical_stop_candidate_2026_10_18.mega_hex_sha256)
})

test('a flash alias cannot become a handheld EEPROM recovery source', () => {
  const remote = hardware.legacy_handheld_remote.mcu_readback
  assert.equal(remote.eeprom_sha256, null)
  assert.equal(remote.eeprom_restore_allowed, false)
  assert.equal(firmware.recovery.handheld_eeprom_verified, false)
  assert.equal(firmware.recovery.handheld_eeprom_restore_allowed, false)
  assert.match(remote.rejected_eeprom_capture_sha256, /^[a-f0-9]{64}$/)
  assert.equal(firmware.recovery.mega_eeprom_bytes, 4096)
  assert.equal(firmware.recovery.mega_eeprom_sha256, firmware.installed.eeprom_backup_sha256)
  assert.match(firmware.recovery.mega_eeprom_sha256, /^[a-f0-9]{64}$/)
})
