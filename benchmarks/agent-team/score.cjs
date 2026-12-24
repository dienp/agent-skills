// Reconstruct the exact visible payloads. No model calls.
const fs = require('node:fs')
const path = require('node:path')
const {createHash} = require('node:crypto')
const assert = require('node:assert/strict')
const encoder = require('js-tiktoken').getEncoding('o200k_base')
const count = text => encoder.encode(text).length
const read = name => fs.readFileSync(path.join(__dirname, name), 'utf8')
const cases = JSON.parse(read('cases.json'))
const hashes = {
  original: 'a9991d92e43a46738e12ef84d98119787351105f0c560f2617b324a4a4ccfdc4',
  updated: 'a7b863f92389c40b6c6d0be6a7301d65c3f1b9943035a8fe50ebee2167e2d12b'
}
const rates = process.argv.slice(2).map(Number)
if (!rates.length) rates.push(1, 4)
assert([2,4].includes(rates.length) && rates.every(x => Number.isFinite(x) && x >= 0),
  'Give input and output rates per 1000 tokens, optionally followed by worker rates')
const [leadIn, leadOut, workerIn = leadIn, workerOut = leadOut] = rates

function prefix(version) {
  const text = JSON.parse(read('instructions.json'))[version]
  assert.equal(createHash('sha256').update(text).digest('hex'), hashes[version],
    'Skill files have changed since these answers were collected. Use the benchmark revision.')
  return text
}

function payload(header, row, answers) {
  const {round,stage} = row
  const get = key => answers.find(a => a.stage === key && a.round === round).answer
  if (stage === 'checks' || stage === 'support') {
    const isChecks = stage === 'checks'
    const file = isChecks ? 'releases.csv' : 'support.md'
    const briefs = get('briefs').trim().split('\n---\n')
    assert.equal(briefs.length, 2)
    return briefs[isChecks ? 0 : 1] + '\n\n' + file + '\n' + cases[file]
  }
  if (stage === 'memo') {
    return header + cases.memo + cases['releases.csv'] + '\n' + cases['support.md'] +
      '\nWorker reports\n' + get('checks') + '\n' + get('support')
  }
  return header + cases[{planning:'plan', decisions:'decision', briefs:'brief'}[stage]]
}

function measure(version) {
  const header = prefix(version)
  const answers = JSON.parse(read(version + '.json'))
  assert.equal(answers.length, 14)
  return answers.map(row => {
    const {stage,round,seconds,answer} = row
    const input = count(payload(header,row,answers))
    const output = count(answer)
    const worker = ['checks','support'].includes(stage)
    const cost = (worker ? input*workerIn + output*workerOut : input*leadIn + output*leadOut)/1000
    if (['checks','support','memo'].includes(stage)) {
      const ids = stage === 'checks' ? [] : ['S3','S5','S6','S7']
      if (stage !== 'support') ids.push('R03','R05','R06','R08','R09','R11')
      for (const id of ids) assert(new RegExp('\\b'+id+'\\b').test(answer), 'Missing '+id)
      for (const line of cases['support.md'].trim().split('\n')) {
        const client = line.split(' | ')[2].split(' ')[0]
        assert(!answer.toLowerCase().includes(client.toLowerCase()), 'Client name found')
      }
    }
    return {stage,round,input,output,leader:worker?0:input+output,reports:worker?output:0,cost,seconds}
  })
}

function total(rows) {
  const sum = key => rows.reduce((acc,r) => acc+r[key],0)
  let pathSeconds = sum('seconds')
  for (const round of [1,2,3]) {
    const times = rows.filter(r => r.round === round && r.reports).map(r => r.seconds)
    if (times.length === 2) pathSeconds -= Math.min(...times)
  }
  return {input:sum('input'),output:sum('output'),leader:sum('leader'),reports:sum('reports'),
    cost:sum('cost'),workSeconds:sum('seconds'),pathSeconds}
}

const results = {}
for (const version of Object.keys(hashes)) {
  const rows = measure(version)
  const planning = rows.filter(r => ['planning','decisions'].includes(r.stage))
  const workflow = rows.filter(r => !planning.includes(r))
  results[version] = {rows,planning:total(planning),workflow:total(workflow),
    runs:[1,2,3].map(n => total(workflow.filter(r => r.round === n))),suite:total(rows)}
}
console.log(JSON.stringify(results, (k,v) => typeof v === 'number' ? +v.toFixed(6) : v, 2))
