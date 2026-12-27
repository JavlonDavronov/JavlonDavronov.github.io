import http from 'node:http';
import { readFile } from 'node:fs/promises';
const KEY=process.env.OPENAI_API_KEY;
const MODEL=process.env.OPENAI_IMAGE_MODEL||'gpt-image-2.6-flare';
const PORT=Number(process.env.PORT||8787);
const HOST='127.0.0.1';
const styles=['classic haircut','textured crop','pompadour','side part','quiff','short haircut'];
let busy=false;
const html=await readFile(new URL('./index.html',import.meta.url));
const common={'Cache-Control':'no-store','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer'};
function json(res,status,data){res.writeHead(status,{...common,'Content-Type':'application/json; charset=utf-8'});res.end(JSON.stringify(data));}
const server=http.createServer(async(req,res)=>{
 const url=new URL(req.url,'http://localhost');
 if(!['localhost','127.0.0.1'].includes((req.headers.host||'').split(':')[0]))return json(res,403,{error:'Local access only'});
 if(req.method==='GET'&&(url.pathname==='/'||url.pathname==='/index.html')){res.writeHead(200,{...common,'Content-Type':'text/html; charset=utf-8'});return res.end(html);}
 if(req.method==='GET'&&url.pathname==='/api/status')return json(res,200,{configured:!!KEY,model:MODEL});
 if(req.method!=='POST'||url.pathname!=='/api/edit')return json(res,404,{error:'Not found'});
 if(!KEY)return json(res,503,{error:'API hali sozlanmagan.'});
 if(req.headers.origin!==('http://'+req.headers.host))return json(res,403,{error:'Same-origin request required'});
 if(req.headers['content-type']!=='image/jpeg')return json(res,415,{error:'JPEG kutilmoqda.'});
 const rawStyle=url.searchParams.get('style');const style=Number(rawStyle);
 if(rawStyle===null||!Number.isInteger(style)||!styles[style])return json(res,400,{error:'Uslub noto‘g‘ri.'});
 if(busy)return json(res,429,{error:'Oldingi so‘rov tugashini kuting.'});
 busy=true;
 try{
 const chunks=[];let length=0;
 for await(const chunk of req){length+=chunk.length;if(length>8*1024*1024){json(res,413,{error:'Rasm juda katta.'});return;}chunks.push(chunk);}
 const photo=Buffer.concat(chunks);if(photo.length<4||photo[0]!==255||photo[1]!==216)return json(res,400,{error:'JPEG yaroqsiz.'});
 const form=new FormData();form.append('model',MODEL);form.append('image',new Blob([photo],{type:'image/jpeg'}),'four-views.jpg');
 form.append('prompt','This four-panel contact sheet shows four views of one consenting person. Top left front, top right right side, bottom left back, bottom right left side. Edit only hairstyle to the user-selected style: '+styles[style]+'. Preserve original identity, facial features, skin texture, clothing, lighting, panel order and viewpoint. Keep haircut plausible for available visible hair; do not add length that is not present. Do not beautify, retouch skin, modify facial structure, or judge appearance. Output one photorealistic 2 by 2 contact sheet with the same four panels. No labels or extra panels.');
 form.append('size','1024x1024');form.append('quality','medium');
 const response=await fetch('https://api.openai.com/v1/images/edits',{method:'POST',headers:{Authorization:'Bearer '+KEY},body:form,signal:AbortSignal.timeout(180000)});
 if(!response.ok)return json(res,response.status===429?429:502,{error:'AI xizmati so‘rovni bajarmadi ('+response.status+'). API ruxsati yoki limitini tekshiring.'});
 const data=await response.json(),b64=data?.data?.[0]?.b64_json;
 if(typeof b64!=='string')return json(res,502,{error:'AI tasvir qaytarmadi.'});const image=Buffer.from(b64,'base64');res.writeHead(200,{...common,'Content-Type':'image/png'});res.end(image);
 }catch(e){if(!res.headersSent)json(res,502,{error:'AI bilan bog‘lanishda xatolik yoki vaqt tugadi.'});}finally{busy=false;}
});
server.listen(PORT,HOST,()=>console.log('Karomat private server: http://'+HOST+':'+PORT+' | API configured='+Boolean(KEY)));
