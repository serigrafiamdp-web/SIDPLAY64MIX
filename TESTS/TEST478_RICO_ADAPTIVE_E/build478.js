// TEST478 reproducible native extension. Input: 00PLAYER.PRG from TEST477 reference disk.
function build478(baseInput){
 const origin=0x3800,buf=[],labels={},fix=[],pc=()=>origin+buf.length;
 const E=(...xs)=>{for(const x of xs){if(!Number.isInteger(x)||x<0||x>255)throw Error("bad byte "+x);buf.push(x)}};
 const L=n=>{if(n in labels)throw Error("duplicate "+n);labels[n]=pc()};
 const W=(op,a)=>{E(op);if(typeof a==="string"){fix.push({o:buf.length,n:a,k:"word"});E(0,0)}else E(a&255,a>>8)};
 const I=(op,a,high=false)=>{E(op);if(typeof a==="string"){fix.push({o:buf.length,n:a,k:high?"hi":"lo"});E(0)}else E(a)};
 const B=(op,n)=>{E(op);fix.push({o:buf.length,n,k:"rel"});E(0)};
 const A=a=>I(0xa9,a),X=a=>I(0xa2,a),Y=a=>I(0xa0,a),lda=a=>W(0xad,a),sta=a=>W(0x8d,a),jsr=a=>W(0x20,a),jmp=a=>W(0x4c,a),ldax=a=>W(0xbd,a),stax=a=>W(0x9d,a),ldx=a=>W(0xae,a),cmp=a=>W(0xcd,a);
 const die="fail";const fatalIfCarry=n=>{B(0x90,n);jmp(die);L(n)};
 const saveZP=(target,tag)=>{X(21);L(tag);E(0xb5,0xc0);stax(target);E(0xca);B(0x10,tag)};
 const restoreZP=(target,tag)=>{X(21);L(tag);ldax(target);E(0x95,0xc0,0xca);B(0x10,tag)};
 // Initial KERNAL loads only; no KERNAL serial I/O after Krill activation.
 L("start");E(0x78,0xd8);X(255);E(0x9a);A(0x37);E(0x85,1);jsr(0xc2e5);jsr(0xc2f0);jsr(0xc309);
 A(0);sta("playing");sta("ready");sta("diag");A(7);sta(0xd020);A(0x3f);sta(0xdd02);lda(0xdd00);E(0x29,0xc7,0x09,3);sta(0xdd00);
 A(5);I(0xa2,"instName");I(0xa0,"instName",true);jsr("kernalLoad");fatalIfCarry("instOK");
 A(8);I(0xa2,"resName");I(0xa0,"resName",true);jsr("kernalLoad");fatalIfCarry("resOK");
 E(0x78);A(0x36);E(0x85,1);lda(0xc410);E(0x85,0xae,0x85,0xba);jsr(0x6000);fatalIfCarry("installOK");
 E(0x78);A(0x35);E(0x85,1);saveZP("loaderZP","saveInitial");A(1);sta("diag");
 lda(0xc411);jsr("stage");jmp("commit");
 L("kernalLoad");jsr(0xffbd);A(1);ldx(0xc410);Y(1);jsr(0xffba);A(0);X(0);Y(0);jsr(0xffd5);E(0x60);
 // Determine next entry from active index.
 L("next");lda(0xc411);E(0x18,0x69,1);cmp(0xc559);B(0x90,"nextOK");A(0);L("nextOK");E(0x60);
 // Existing main loop timer hook: stage the next entry once at >=5 s.
 L("tick");jsr(0xc245);lda(0xc41a);B(0xd0,"tickDone");lda(0xc417);B(0xd0,"tickStage");lda(0xc416);E(0xc9,5);B(0x90,"tickDone");L("tickStage");jsr("next");jsr("ensure");L("tickDone");E(0x60);
 // Both automatic and manual fade start: validate that exact target is staged.
 L("fade");lda(0xc413);jsr("ensure");A(1);sta(0xc41a);A(2);sta(0xd020);A(25);sta(0xc41e);E(0x60);
 L("ensure");sta("requested");lda("ready");B(0xf0,"ensureLoad");lda("requested");cmp("pending");B(0xd0,"ensureLoad");E(0x60);L("ensureLoad");lda("requested");jmp("stage");
 // Stage target to $5000. Never overwrite active tune; IRQ keeps it playing.
 L("stage");E(0x78);sta("pending");A(0);sta("ready");A(2);sta("diag");ldx("pending");ldax(0xc439);sta("filename1");ldax(0xc445);sta("filename2");
 // Clear all 39 pages before load, including reused installer region.
 A(0x50);sta("clearHigh");X(39);Y(0);A(0);L("clear");E(0x99,0x00);L("clearHigh");E(0x50,0xc8);B(0xd0,"clear");W(0xee,"clearHigh");E(0xca);B(0xd0,"clear");
 saveZP("musicZP","saveStageMusic");restoreZP("loaderZP","restoreStageLoader");
 lda("playing");B(0xf0,"noIRQ");jsr("enableIRQ");E(0x58);L("noIRQ");A(0);I(0xa2,"filename");I(0xa0,"filename",true);jsr(0x9000);E(0x78);fatalIfCarry("readOK");
 jsr("disableIRQ");saveZP("loaderZP","saveStageLoader");restoreZP("musicZP","restoreStageMusic");
 // Staged code must contain the exact expected fade-store opcode.
 lda(0x5114);E(0xc9,0x8d);B(0xf0,"opOK");jmp(die);L("opOK");lda(0x5115);E(0xc9,0x18);B(0xf0,"loOK");jmp(die);L("loOK");lda(0x5116);E(0xc9,0xd4);B(0xf0,"hiOK");jmp(die);L("hiOK");
 A(1);sta("ready");A(3);sta("diag");A(4);sta(0xd020);E(0x60);
 // During Krill transfer, direct raster IRQ under RAM vectors ($01=$35).
 L("enableIRQ");A(0x35);E(0x85,1);I(0xa9,"irq");sta(0xfffe);I(0xa9,"irq",true);sta(0xffff);I(0xa9,"nmi");sta(0xfffa);I(0xa9,"nmi",true);sta(0xfffb);lda(0xd011);E(0x29,0x7f);sta(0xd011);A(0);sta(0xd012);A(0x0f);sta(0xd019);A(1);sta(0xd01a);E(0x60);
 L("disableIRQ");A(0);sta(0xd01a);A(0x0f);sta(0xd019);E(0x60);
 L("nmi");E(0x40);
 L("irq");E(0x48,0x8a,0x48,0x98,0x48,0xd8);A(1);sta(0xd019);E(0xa5,1,0x48);A(0x35);E(0x85,1);
 saveZP("loaderIRQZP","irqSave");restoreZP("musicZP","irqMusic");A(0);X(0);Y(0);jsr(0x1003);A(0x35);E(0x85,1,0xd8);
 saveZP("musicZP","irqSaveMusic");restoreZP("loaderIRQZP","irqRestore");jsr(0xc245);W(0xee,"irqCount");E(0x68,0x85,1,0x68,0xa8,0x68,0xaa,0x68,0x40);
 // Commit at end of fade; no disk access. Original INIT and UI run unchanged.
 L("commit");E(0x78);lda("ready");B(0xd0,"hasStage");jmp(die);L("hasStage");lda("pending");cmp(0xc411);B(0xf0,"rightStage");jmp(die);L("rightStage");A(0);sta("playing");sta("ready");A(4);sta("diag");A(0x50);sta("copySrcHi");A(0x10);sta("copyDstHi");X(39);Y(0);L("copy");E(0xb9,0x00);L("copySrcHi");E(0x50,0x99,0x00);L("copyDstHi");E(0x10,0xc8);B(0xd0,"copy");W(0xee,"copySrcHi");W(0xee,"copyDstHi");E(0xca);B(0xd0,"copy");jmp(0xc09b);
 L("afterInit");A(0x35);E(0x85,1);A(1);sta("playing");jmp(0xc11f);
 L("fail");E(0x78);jsr("disableIRQ");A(0xff);sta("diag");jmp(0xc3f3);
 L("instName");E(...Array.from("INSTA",c=>c.charCodeAt(0)));L("resName");E(...Array.from("RESIDENT",c=>c.charCodeAt(0)));
 L("filename");E(0x54);L("filename1");E(0x30);L("filename2");E(0x31,0);
 for(const n of ["playing","ready","pending","requested","diag","irqCount"]){L(n);E(0)}
 for(const n of ["loaderZP","musicZP","loaderIRQZP"]){L(n);E(...Array(22).fill(0))}
 for(const f of fix){const a=labels[f.n];if(a===undefined)throw Error("unknown "+f.n);if(f.k==="word"){buf[f.o]=a&255;buf[f.o+1]=a>>8}else if(f.k==="rel"){const q=a-(origin+f.o+1);if(q< -128||q>127)throw Error("branch out of range "+f.n+" "+q);buf[f.o]=q&255}else buf[f.o]=f.k==="hi"?a>>8:a&255}
 if(buf.length>0x800)throw Error("extension too large");
 const p=baseInput.slice(),offset=a=>0x76+a-0xc000;
 function patch(a,expected,replacement){const o=offset(a);if(!expected.every((x,i)=>p[o+i]===x))throw Error("patch guard "+a.toString(16));p.set(replacement,o)}
 const jump=(op,name)=>[op,labels[name]&255,labels[name]>>8];
 patch(0xc036,[0x78,0xd8,0xa2],jump(0x4c,"start"));
 patch(0xc195,[0x20,0x45,0xc2],jump(0x20,"tick"));
 patch(0xc1f4,[0xa9,1,0x8d],jump(0x4c,"fade"));
 patch(0xc1f1,[0x4c,0x36,0xc0],jump(0x4c,"commit"));
 patch(0xc11b,[0xa9,0x35,0x85,1],[...jump(0x4c,"afterInit"),0xea]);
 // Bootstrap: existing 9 pages to $C000, then append a second copy stub.
 const boot=0x0801+p.length-2,stubLen=8*11+3,source=boot+stubLen,stub=[];
 for(let i=0;i<8;i++){const s=source+256*i,t=origin+256*i;stub.push(0xa2,0,0xbd,s&255,s>>8,0x9d,t&255,t>>8,0xe8,0xd0,0xf7)}
 stub.push(0x4c,0,0xc0);if(stub.length!==stubLen||p[0x73]!==0x4c||p[0x74]!==0||p[0x75]!==0xc0)throw Error("bootstrap guard");
 p.set([0x4c,boot&255,boot>>8],0x73);const out=new Uint8Array(p.length+stub.length+0x800);out.set(p);out.set(stub,p.length);out.set(buf,p.length+stub.length);
 return {prg:out,labels,extensionBytes:buf.length,boot,source};
}
if(typeof module!=='undefined')module.exports=build478;
