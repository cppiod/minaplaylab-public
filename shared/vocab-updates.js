/* Apply each vocabulary packet once. Preserve custom definitions, edits, and later deletions. */
(function(scope){
 'use strict';
 function mergeVocabularyUpdate(state,update){
  if(!update||state.contentUpdates?.includes(update.key))return false;
  const normalize=s=>String(s).toLowerCase().replace(/[^a-z0-9]/g,'');
  const rootKey=s=>normalize(s.split('(')[0]);
  const known=new Set(state.roots.flatMap(r=>r.words.map(w=>normalize(w.word))));
  state.next=Math.max(state.next||10000,...state.roots.flatMap(r=>[r.id,...r.words.map(w=>w.id)]));
  for(const incoming of update.roots){
   const missing=incoming.words.filter(w=>!known.has(normalize(w.word)));
   if(!missing.length)continue;
   let root=state.roots.find(r=>rootKey(r.name)===rootKey(incoming.name));
   if(!root){root={id:++state.next,name:incoming.name,words:[]};state.roots.push(root)}
   for(const word of missing){root.words.push({id:++state.next,word:word.word,definition:word.definition});known.add(normalize(word.word))}
  }
  state.contentUpdates=[...(state.contentUpdates||[]),update.key];return true;
 }
 scope.MinaMergeVocabularyUpdate=mergeVocabularyUpdate;
 if(typeof module!=='undefined')module.exports=mergeVocabularyUpdate;
})(typeof window!=='undefined'?window:globalThis);
