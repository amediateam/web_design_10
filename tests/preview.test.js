import {test} from 'node:test';
import assert from 'node:assert/strict';
import {filterByRegion} from '../src/utils/filter.js';
import {destinations,regions} from '../src/data/demo.js';
import {submitPreview} from '../src/services/signup.js';
test('sample region filters',()=>{for(const r of regions)assert.equal(filterByRegion(destinations,r).length,1);assert.deepEqual(filterByRegion(destinations,'unknown'),[])});
test('forms fail safely',()=>{for(const k of ['creator','newsletter'])assert.equal(submitPreview(k).ok,false);assert.throws(()=>submitPreview('unknown'))});