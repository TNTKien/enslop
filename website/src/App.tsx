import { useEffect, useState } from "react";
import { ArrowDownRight, ArrowUpRight, BookOpen, Check, ChevronRight, Code2, Github, Layers3, Monitor, Smartphone, Sparkles, WandSparkles } from "lucide-react";
import { ArchetypePreview } from "./variants/ArchetypePreview";
import { PlainPreview } from "./components/PlainPreview";
import { useSpecimenState } from "./hooks/useSpecimenState";
import { archetypes, isArchetype, isSpecimen, levels, specimens } from "./model";
import type { Archetype, Intensity, Specimen, Viewport } from "./model";

const query = new URLSearchParams(window.location.search);
const startingArchetype = isArchetype(query.get("style")) ? query.get("style") as Archetype : "cosmic-ai";
const startingSpecimen = isSpecimen(query.get("specimen")) ? query.get("specimen") as Specimen : "notebook";
const startingLevel = Number(query.get("level"));
const initialIntensity: Intensity = startingLevel === 1 || startingLevel === 2 || startingLevel === 3 ? startingLevel : 2;

export default function App() {
  const [specimen, setSpecimen] = useState<Specimen>(startingSpecimen);
  const [archetype, setArchetype] = useState<Archetype>(startingArchetype);
  const [intensity, setIntensity] = useState<Intensity>(initialIntensity);
  const [viewport, setViewport] = useState<Viewport>("desktop");
  const state = useSpecimenState();
  const style = archetypes.find((item) => item.id === archetype)!;
  const sample = specimens.find((item) => item.id === specimen)!;
  useEffect(() => {
    const url = new URL(window.location.href);
    url.searchParams.set("specimen", specimen);
    url.searchParams.set("style", archetype);
    url.searchParams.set("level", String(intensity));
    window.history.replaceState(null, "", url);
  }, [specimen, archetype, intensity]);

  return (
    <div className="site-shell">
      <div className="announcement"><span className="announcement-pulse"/> INTRODUCING THE SLOP LABORATORY <span className="announcement-separator">/</span> THE ARTIFICIAL AESTHETICS DEPARTMENT <span className="announcement-arrow">↗</span></div>
      <header className="site-header" id="top">
        <a href="#top" className="site-brand" aria-label="Enslop home"><span className="brand-sigil">✳</span> enslop<span className="brand-dot">.</span><sup>™</sup></a>
        <div className="header-links"><a href="#laboratory">The Laboratory</a><a href="#archetypes">Styles</a><a href="https://github.com/TNTKien/enslop" target="_blank" rel="noopener noreferrer"><Github size={15}/> GitHub <ArrowUpRight size={14}/></a></div>
      </header>
      <section className="intro">
        <div className="intro-left">
          <div className="eyebrow-dark"><span className="badge-sigil">✦</span> RELEASE 1.1 / THE EXPERIMENTAL GALLERY</div>
          <h1>Artificial.<br/><span>By design.</span></h1>
          <p className="intro-lede">Five distinctly questionable design languages. Three escalating levels of excess. One perfectly functional app underneath.</p>
          <div className="intro-pills"><span><Check size={13}/> No fake capabilities</span><span><Check size={13}/> Same working data</span><span><Check size={13}/> 100% intentional</span></div>
        </div>
        <div className="intro-graphic" aria-hidden="true"><div className="graphic-corner">EXPERIMENT NO. 001<br/>EST. IN TOO MUCH CSS</div><div className="graphic-orbit"><span>✦</span><i/><i/><i/></div><div className="graphic-number">5 × 3</div><div className="graphic-sub">STYLES × INTENSITIES<br/>FORTY-FIVE WAYS TO OVERDESIGN</div></div>
      </section>
      <div className="section-divider"><span>01 / THE LABORATORY</span><span>IT IS NOT SUPPOSED TO LOOK HUMAN <span aria-hidden="true">✳</span></span></div>
      <main className="laboratory" id="laboratory">
        <aside className="lab-controls" aria-label="Preview controls">
          <div className="control-top"><div className="control-icon"><Layers3 size={20}/></div><div><h2>Experiment setup</h2><p>Adjust the questionable taste.</p></div></div>
          <div className="control-group">
            <label htmlFor="specimen-select"><span className="control-number">01</span> Subject / specimen</label>
            <select id="specimen-select" data-testid="specimen-select" value={specimen} onChange={(e) => setSpecimen(e.target.value as Specimen)}>
              {specimens.map((item) => <option value={item.id} key={item.id}>{item.name}</option>)}
            </select>
            <p className="control-help">{sample.description}</p>
          </div>
          <div className="control-group">
            <label htmlFor="archetype-select"><span className="control-number">02</span> School of slop</label>
            <select id="archetype-select" data-testid="archetype-select" value={archetype} onChange={(e) => setArchetype(e.target.value as Archetype)}>
              {archetypes.map((item) => <option value={item.id} key={item.id}>{item.name}</option>)}
            </select>
            <p className="control-help">{style.signature}</p>
          </div>
          <fieldset className="control-group intensity-group"><legend><span className="control-number">03</span> Saturation level</legend><div className="level-picker" role="group" aria-label="Slop intensity">
            {([1,2,3] as const).map((level) => <button key={level} type="button" data-testid={`level-${level}`} className={intensity === level ? "active" : ""} aria-pressed={intensity === level} onClick={() => setIntensity(level)}><span>0{level}</span><small>{levels[level].name}</small></button>)}
          </div><p className="control-help">{levels[intensity].description}</p></fieldset>
          <fieldset className="control-group"><legend><span className="control-number">04</span> Preview viewport</legend><div className="viewport-picker">
            <button type="button" className={viewport === "desktop" ? "active" : ""} aria-pressed={viewport === "desktop"} onClick={() => setViewport("desktop")} data-testid="viewport-desktop"><Monitor size={16}/> Desktop</button>
            <button type="button" className={viewport === "mobile" ? "active" : ""} aria-pressed={viewport === "mobile"} onClick={() => setViewport("mobile")} data-testid="viewport-mobile"><Smartphone size={16}/> Mobile</button>
          </div></fieldset>
          <div className="control-bottom"><div className="control-bottom-icon"><Sparkles size={17}/></div><strong>Slop-Driven Development™</strong><p>Professional aesthetics. Questionable intent. Actual functionality.</p></div>
        </aside>
        <div className="lab-main">
          <div className="lab-heading"><div><span className="section-kicker">CONTROLLED AESTHETIC EXPERIMENTS</span><h2>Same app. <em>Different delusions.</em></h2></div><div className="lab-counter"><span>SPECIMEN</span><strong>001—045</strong></div></div>
          <div className="preview-toolbar"><div className="preview-indicator"><span className="status-dot"/><span>LIVE REACT PREVIEW</span></div><div className="preview-tags"><span>{style.alias}</span><span>LEVEL 0{intensity}</span><span>{viewport.toUpperCase()}</span></div></div>
          <div className={`preview-grid ${viewport === "mobile" ? "viewport-mobile" : ""}`} data-testid="comparison-grid">
            <article className="before-pane" aria-label="Before makeover">
              <div className="pane-title"><div><span className="pane-dot neutral"/><strong>Before</strong></div><span>NO SLOP</span></div>
              <div className="pane-content before-content"><PlainPreview specimen={specimen} state={state}/></div>
              <div className="pane-footer"><span>00 / The ordinary original</span><Check size={13}/></div>
            </article>
            <article className="after-pane" aria-label="After makeover">
              <div className="pane-title"><div><span className="pane-dot fancy"/><strong>After</strong></div><span>ENSL0P'D ✳</span></div>
              <div className="pane-content after-content" data-testid="after-preview">
                <ArchetypePreview specimen={specimen} archetype={archetype} intensity={intensity} state={state}/>
              </div>
              <div className="pane-footer"><span>{style.name} / Level {intensity}</span><WandSparkles size={14}/></div>
            </article>
          </div>
          <div className="evidence-strip"><div className="evidence-icon"><Code2 size={18}/></div><div><strong>What you're seeing is a real interactive React component.</strong><p>Both previews share the same working state. These v1.1 layouts are not the legacy v1.0 source snapshots, so archived Slop Meter scores are intentionally not displayed as their measurements.</p></div><a href="https://github.com/TNTKien/enslop/tree/main/examples/before-after" target="_blank" rel="noopener noreferrer">Inspect the source archive <ArrowUpRight size={14}/></a></div>
          <div className="lab-footnote"><span>✦</span><span>For the definitive test, try adding a note or completing a task, then change the style.</span></div>
        </div>
      </main>
      <section className="archetype-section" id="archetypes"><div className="section-divider"><span>02 / THE FIVE SCHOOLS OF SLOP</span><span>ALL DISTINCTIONS ENTIRELY INTENTIONAL <span aria-hidden="true">✳</span></span></div><div className="archetype-heading"><h2>Pick your<br/><em>poison.</em></h2><p>These aren't five colourways of one template. Each is built as its own composition, with different chrome, hierarchy, density and motion.</p></div><div className="archetype-cards">{archetypes.map((item,index)=><button key={item.id} type="button" onClick={() => {setArchetype(item.id);document.getElementById("laboratory")?.scrollIntoView({behavior:"smooth"});}} className={archetype===item.id ? "archetype-card selected" : "archetype-card"} aria-pressed={archetype===item.id}><span className={`archetype-swatch archetype-swatch-${index}`}><span/><span/><span/></span><small>0{index+1} / ARCHETYPE</small><strong>{item.name}</strong><span className="archetype-description">{item.signature}</span><ChevronRight size={16}/></button>)}</div></section>
      <section className="closing"><div><span className="section-kicker">03 / TURN AN ACTUAL APP INTO A WORK OF QUESTIONABLE ART</span><h2>Your app deserves<br/>a little <em>artificiality.</em></h2><p>Install the portable Enslop skills and let your coding agent handle the makeover. All four work across supported agent environments.</p></div><div className="install-card"><span className="terminal-top"><span>● ● ●</span> ~/your-app</span><code>npx skills add TNTKien/enslop</code><a href="https://github.com/TNTKien/enslop/blob/main/docs/INSTALL.md" target="_blank" rel="noopener noreferrer">Installation & compatibility <ArrowUpRight size={16}/></a></div></section>
      <footer className="site-footer"><a href="#top" className="site-brand"><span className="brand-sigil">✳</span> enslop<span className="brand-dot">.</span></a><span>Making artificial intelligence look artificial again.</span><div><a href="https://github.com/TNTKien/enslop" target="_blank" rel="noopener noreferrer"><Github size={15}/> Source</a><a href="https://github.com/TNTKien/enslop/blob/main/docs/SHOWCASE.md" target="_blank" rel="noopener noreferrer"><BookOpen size={15}/> Lab notes <ArrowUpRight size={14}/></a></div></footer>
      <a href="#laboratory" className="back-to-lab">Return to the lab <ArrowDownRight size={15}/></a>
    </div>
  );
}
