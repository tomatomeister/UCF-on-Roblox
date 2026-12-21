// Exercise the offline guide's event handlers with a small DOM fixture.
const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync('release/1.31/Coverage.html','utf8');
const nodes={}
for(const [,id] of html.matchAll(/ id="([^"]+)"/g)){
 assert(!nodes[id])
 nodes[id]={id,value:"",getBBox(){return {x:2,y:3,width:60,height:48}},getAttribute(){return "original"},setAttribute(k,v){this[k]=v},classList:{add(){},remove(){}},append(...args){this.children=args},replaceChildren(...args){this.options=args}}
}
nodes.pick.options=[...html.matchAll(/<option value="([^"]*)">([^<]*)<\/option>/g)].map(([,value,text])=>({value,text}))
assert.equal(nodes.pick.options.length,231)
const document={getElementById:id=>nodes[id],querySelector(){return null},createElement(){return {}}}
new Function("document",html.split('<script>')[1].split('</script>')[0])(document)
assert.equal(nodes.card.children[0].textContent,'Tower III')
for(const o of nodes.pick.options.slice(1)){
 nodes.query.value=o.value;nodes.query.oninput()
 assert.equal(nodes.pick.value,o.value)
 nodes.focusMap.onclick();assert.equal(nodes.map.viewBox,'-63 -62 190 178')
 nodes.reset.onclick();assert.equal(nodes.map.viewBox,'original')
 nodes.map.onclick({target:nodes[o.value]});assert.equal(nodes.pick.value,o.value)
}
nodes.query.value='no-such-example';nodes.query.oninput();assert.equal(nodes.card.textContent,'No matches.')
console.log('230 footprint search, selection, zoom and reset tests passed')
nodes.estimated.onclick()
assert.equal(nodes.pick.options.length,68)
const estimated=new Set(nodes.pick.options.slice(1).map(o=>o.value))
nodes.studied.onclick()
assert.equal(nodes.pick.options.length,56)
for(const item of nodes.pick.options.slice(1))assert(!estimated.has(item.value))
nodes.query.value='CREOL'
nodes.query.oninput()
assert.equal(nodes.pick.value,'a308490426')
nodes.reset.onclick()
assert.equal(nodes.pick.options.length,231)
console.log('Baseline groups, nested search and reset passed')
