const form=document.querySelector('#quiz'), result=document.querySelector('#result');
let active=[...questions], graded=false;
function render(){
 graded=false;result.hidden=true;form.replaceChildren();
 for(const q of active){
  const field=document.createElement('fieldset');field.id=`q-${q.id}`;
  const legend=document.createElement('legend'),tag=document.createElement('span');tag.className='tag';tag.textContent=q.topic;legend.append(tag,`${q.id+1}. ${q.prompt}`);field.append(legend);
  q.options.forEach((option,i)=>{const label=document.createElement('label'),input=document.createElement('input');input.type='radio';input.name=`q${q.id}`;input.value=i;input.required=true;label.append(input,option);field.append(label)});
  form.append(field);
 }
 document.querySelectorAll('[type=submit]').forEach(b=>b.disabled=false);update();
}
function update(){const answered=form.querySelectorAll('input:checked').length;document.querySelector('#count').textContent=`${answered} / ${active.length} answered`;const p=document.querySelector('#progress');p.max=active.length;p.value=answered;}
form.addEventListener('change',update);
form.addEventListener('submit',e=>{
 e.preventDefault();if(graded||!form.reportValidity())return;graded=true;
 const missed=[];
 for(const q of active){
  const field=document.querySelector(`#q-${q.id}`),selected=Number(field.querySelector('input:checked').value),right=selected===q.answer;
  if(!right)missed.push(q);
  field.querySelectorAll('input').forEach(input=>{input.disabled=true;const i=Number(input.value);if(i===q.answer)input.parentElement.classList.add('correct');else if(i===selected)input.parentElement.classList.add('incorrect')});
  const feedback=document.createElement('p');feedback.className='feedback';feedback.textContent=`${right?'Correct.':'Review this.'} Answer: ${q.options[q.answer]}. ${q.explanation}`;field.append(feedback);
 }
 const score=active.length-missed.length,percent=Math.round(score/active.length*100);result.replaceChildren();
 const title=document.createElement('h2');title.textContent=`${score} / ${active.length} correct · ${percent}%`;
 const message=document.createElement('p');message.textContent=missed.length?'Read the explanations below, then try the missed questions again. Your practice score is not a prediction of your test grade.':'You answered every question correctly! Explain the water cycle and the limits of the square model aloud to check your understanding.';result.append(title,message);
 const actions=document.createElement('div');actions.className='actions';
 if(missed.length){const retry=document.createElement('button');retry.type='button';retry.textContent=`Practise ${missed.length} missed question${missed.length===1?'':'s'}`;retry.onclick=()=>{active=missed;render();form.querySelector('input').focus()};actions.append(retry)}
 const all=document.createElement('button');all.type='button';all.className='secondary';all.textContent='Try all 30 again';all.onclick=restart;actions.append(all);result.append(actions);result.hidden=false;document.querySelectorAll('[type=submit]').forEach(b=>b.disabled=true);result.focus();result.scrollIntoView({block:'start'});
});
function restart(){active=[...questions];render();form.querySelector('input').focus()}
document.querySelector('#restart').onclick=restart;render();
