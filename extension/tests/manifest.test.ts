import assert from 'node:assert/strict';
import { test } from 'node:test';
// @ts-expect-error: plain JavaScript, without types
import { manifest } from '../scripts/manifest.mjs';

test('Firefox asks about data when GitHub is connected, not at install', () => {
  const built = manifest('firefox', { version: '1', clientId: 'x' }) as any;
  assert.deepEqual(built.browser_specific_settings.gecko.data_collection_permissions, { required: ['none'], optional: ['authenticationInfo', 'websiteContent'] });
});

test('the description fits in the stores, which allow 132 characters', () => {
  assert.ok(manifest('chrome', { version: '1', clientId: 'x' }).description.length <= 132);
});
