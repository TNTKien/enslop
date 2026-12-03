import { ArrowRight, Bell, ChartNoAxesCombined, CheckCheck, ChevronDown, CircleDot, Command, Compass, Layers, LockKeyhole, Orbit, PanelsTopLeft, Rocket, Sparkles, WandSparkles } from "lucide-react";
import { motion, useReducedMotion } from "motion/react";
import type { ReactNode, CSSProperties } from "react";
import type { Archetype, Intensity, Specimen } from "../model";
import type { SpecimenState } from "../hooks/useSpecimenState";
import { Workspace } from "../components/Workspace";
import purple from "./purple.module.css";
import glass from "./glass.module.css";
import insight from "./insight.module.css";
import cosmic from "./cosmic.module.css";
import enterprise from "./enterprise.module.css";

export type VariantProps = { specimen: Specimen; archetype: Archetype; intensity: Intensity; state: SpecimenState };
type Inner = Omit<VariantProps, "archetype">;

function copyFor(specimen: Specimen) {
  if (specimen === "notebook") return { object: "your ideas", noun: "Your notebook", category: "Notes" };
  if (specimen === "dashboard") return { object: "your workflow", noun: "Your projects", category: "Tasks" };
  return { object: "your content", noun: "Your stories", category: "Editorial" };
}
function quantity(specimen: Specimen, state: SpecimenState) {
  return specimen === "dashboard" ? `${state.completed}/${state.tasks.length} COMPLETE` : specimen === "notebook" ? `${state.notes.length} SAVED NOTES` : "1 ARTICLE";
}
function Arrival({ children, className, delay = 0 }: { children: ReactNode; className?: string; delay?: number }) {
  const reduce = useReducedMotion();
  return <motion.div className={className} initial={reduce ? false : { opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: reduce ? 0 : 0.45, delay: reduce ? 0 : delay }}>{children}</motion.div>;
}

function Purple({ specimen, intensity, state }: Inner) {
  const c = copyFor(specimen);
  return (
    <section className={`${purple.stage} ${purple[`level${intensity}`]}`} data-layout="marketing-canvas" data-level={intensity}>
      <div className={purple.aura} aria-hidden="true" data-slop-decoration />
      <header className={purple.nav}><div className={purple.brand}><Sparkles size={18}/> lumina<span>flow</span></div><span className={purple.navright}>A NEW WAY TO WORK <span className={purple.navstar}>✦</span></span></header>
      <Arrival className={purple.hero}>
        <span className={purple.eyebrow}>✦ THE NEXT GENERATION OF {c.category.toUpperCase()}</span>
        <h2>{intensity === 1 ? `A better space for ${c.object}.` : intensity === 2 ? <>Unlock ​<span>every possibility.</span></> : <>Reimagine. Reinvent.<br/><span>Revolutionize everything.</span></>}</h2>
        <p>{intensity === 1 ? "A familiar workspace with a suspiciously shiny finish." : intensity === 2 ? `One beautifully simple place to elevate ${c.object} and make every moment count.` : `Supercharge ${c.object} with a seamlessly intuitive, effortlessly delightful, next-level experience. Built for the journey ahead.`}</p>
        <a href="#preview-workspace" className={purple.cta}>Explore your workspace <ArrowRight size={16}/></a>
        {intensity >= 2 && <div className={purple.pills} data-slop-decoration><span>✧ Effortlessly intuitive</span><span>◆ Thoughtfully crafted</span>{intensity === 3 && <span>✦ Beautifully revolutionary</span>}</div>}
      </Arrival>
      <div className={purple.bento}>
        <Arrival className={purple.mainCard} delay={0.06}><div className={purple.cardHeading}><span>YOUR WORKSPACE</span><span>✦ PERSONAL EDITION</span></div><div id="preview-workspace"><Workspace specimen={specimen} state={state}/></div></Arrival>
        {intensity >= 2 && <Arrival className={purple.sideCard} delay={0.12}><div className={purple.featureIcon}><WandSparkles size={20}/></div><h3>Everything, elevated.</h3><p>The familiar essentials, now presented with an unreasonable amount of polish.</p><div className={purple.miniMetric}>{quantity(specimen,state)}</div></Arrival>}
        {intensity === 3 && <Arrival className={purple.extraCard} delay={0.18} ><div data-slop-decoration className={purple.miniOrb}>✦</div><span>THE ART OF DOING MORE</span><h3>One platform.<br/>Infinite possibility.</h3><p>No new features. Just dramatically more marketing.</p></Arrival>}
      </div>
      <footer className={purple.foot}>MADE FOR WHAT'S NEXT <span>✦</span> A PARODY SHOWCASE</footer>
    </section>
  );
}

function Glass({ specimen, intensity, state }: Inner) {
  const c = copyFor(specimen);
  return (
    <section className={`${glass.stage} ${glass[`level${intensity}`]}`} data-layout="glass-workspace" data-level={intensity}>
      <span className={glass.orbOne} data-slop-decoration aria-hidden="true"/><span className={glass.orbTwo} data-slop-decoration aria-hidden="true"/>
      <div className={glass.shell}>
        <header className={glass.topbar}><div className={glass.logo}><Layers size={18}/> GLASS<span>OS</span></div><span>THE TRANSLUCENT WORKSPACE</span><div className={glass.user}>◌</div></header>
        <div className={glass.workspaceGrid}>
          {intensity >= 2 && <aside className={glass.rail}><span className={glass.railHeader}>SPACES</span><span className={glass.railActive}><PanelsTopLeft size={16}/> Overview</span><span><CircleDot size={16}/> Collections</span><span><Bell size={16}/> Activity</span><div className={glass.railBottom}>GLASS SYSTEM / 01</div></aside>}
          <Arrival className={glass.content}>
            <div className={glass.windowHeader}><div className={glass.traffic}><i/><i/><i/></div><span>workspace / {c.category.toLowerCase()}</span><span>◈</span></div>
            <div className={glass.contentInner}>
              <div className={glass.eyebrow}>AN ELEVATED PERSPECTIVE <span>✦</span></div>
              <h2>{intensity === 1 ? "A clearer way to work." : intensity === 2 ? "Your ideas, in another dimension." : "The future looks crystal clear."}</h2>
              <p>{intensity === 3 ? "Every moment, refracted through a seamlessly connected universe of possibility." : "All the essentials. Every surface, a little more transparent."}</p>
              <div id="preview-workspace"><Workspace specimen={specimen} state={state}/></div>
            </div>
          </Arrival>
          {intensity === 3 && <aside className={glass.sidePane} data-slop-decoration><div className={glass.sideGlow}>✧</div><span>LIVE PERSPECTIVE</span><h3>See it all.<br/>Feel it all.</h3><p>A dashboard for your dashboard. Because glass can always be glassier.</p><div className={glass.sideCount}>{quantity(specimen,state)}</div></aside>}
        </div>
        <footer className={glass.footer}>FROSTED BY DESIGN <span>◈</span> REAL DATA, FICTIONAL AMBIENCE</footer>
      </div>
    </section>
  );
}

function Insight({ specimen, intensity, state }: Inner) {
  const c = copyFor(specimen);
  const percent = specimen === "dashboard" ? Math.round((state.completed / state.tasks.length) * 100) : 100;
  return (
    <section className={`${insight.stage} ${insight[`level${intensity}`]}`} data-layout="analytics-console" data-level={intensity}>
      <aside className={insight.sidebar}><div className={insight.brand}><ChartNoAxesCombined size={19}/> insight<span>ly</span></div><span className={insight.sidebarLabel}>WORKSPACE</span><span className={insight.navActive}><PanelsTopLeft size={16}/> Overview</span><span><ChartNoAxesCombined size={16}/> Reports</span>{intensity >= 2 && <><span><Layers size={16}/> Intelligence</span><span><Compass size={16}/> Explore</span></>}<div className={insight.sidebarFoot}>YOUR PERSONAL CONSOLE</div></aside>
      <div className={insight.content}>
        <header className={insight.topbar}><span>Workspace <span className={insight.slash}>/</span> Overview</span><span className={insight.period}>THIS SESSION <ChevronDown size={14}/></span></header>
        <div className={insight.heading}><div><span className={insight.eyebrow}>DECISIONS, BEAUTIFULLY QUANTIFIED</span><h2>{intensity === 1 ? "Your overview" : intensity === 2 ? "Insights that inspire." : "Turn everything into an insight."}</h2><p>Understand {c.object} at a glance. No imaginary data, ever.</p></div>{intensity === 3 && <span className={insight.aiBadge} data-slop-decoration>✦ DATA-INSPIRED MAGIC</span>}</div>
        <div className={insight.metrics}>
          <div className={insight.metric}><span>Items in view</span><strong>{specimen === "dashboard" ? state.tasks.length : specimen === "notebook" ? state.notes.length : 1}</strong><small>Actual workspace items</small></div>
          {intensity >= 2 && <div className={insight.metric}><span>{specimen === "dashboard" ? "Completed tasks" : "Current session"}</span><strong>{specimen === "dashboard" ? state.completed : "01"}</strong><small>Live, not fabricated</small></div>}
          {intensity === 3 && <><div className={insight.metric}><span>Completion index</span><strong>{percent}%</strong><small>Derived from visible data</small></div><div className={insight.metric} data-slop-decoration><span>Insights unlocked</span><strong>✦</strong><small>A proudly decorative KPI</small></div></>}
        </div>
        <div className={insight.bodyGrid}>
          <Arrival className={insight.card}><div className={insight.cardTop}><span>YOUR DATA, IN CONTEXT</span><span>● LIVE</span></div><div id="preview-workspace"><Workspace specimen={specimen} state={state}/></div></Arrival>
          {intensity >= 2 && <aside className={insight.chartCard}><span className={insight.chartEyebrow}>THE BIG PICTURE</span><h3>Momentum</h3><div className={insight.ring} style={{"--progress":`${percent}%`} as CSSProperties}><span>{percent}%</span></div><p>{specimen === "dashboard" ? "Percentage of checked tasks." : "An illustrative ring; no performance claim."}</p>{intensity === 3 && <div className={insight.barChart} data-slop-decoration><i/><i/><i/><i/><i/><i/><i/></div>}</aside>}
        </div>
      </div>
    </section>
  );
}

function Cosmic({ specimen, intensity, state }: Inner) {
  const c = copyFor(specimen);
  return (
    <section className={`${cosmic.stage} ${cosmic[`level${intensity}`]}`} data-layout="orbital-stage" data-level={intensity}>
      <span className={cosmic.stars} aria-hidden="true"/><div className={cosmic.cornerTop}>✧ NEBULA<span>OS</span> / EXPERIMENT 01</div><div className={cosmic.cornerRight}>TRANSCEND THE ORDINARY <span>↗</span></div>
      <div className={cosmic.orbitGrid}>
        {intensity >= 2 && <div className={cosmic.orbitScene} data-slop-decoration aria-hidden="true"><span className={cosmic.orbitOuter}/><span className={cosmic.orbitMiddle}/><span className={cosmic.orbitCore}><Orbit size={54}/></span><span className={cosmic.satelliteOne}>✦</span><span className={cosmic.satelliteTwo}>✧</span>{intensity === 3 && <span className={cosmic.satelliteThree}>✺</span>}</div>}
        <Arrival className={cosmic.hero}><div className={cosmic.micro}>◉ PERSONAL UNIVERSE / {c.category.toUpperCase()}</div><h2>{intensity === 1 ? "A brighter space." : intensity === 2 ? <>Your next<br/><em>frontier.</em></> : <>Beyond the<br/><em>possible.</em></>}</h2><p>{intensity === 1 ? `A calmer place for ${c.object}.` : intensity === 2 ? `Orbit around what matters. A new perspective on ${c.object}.` : `Enter the limitless constellation of ${c.object}. An effortlessly transcendent tomorrow starts here.`}</p>{intensity === 3 && <div className={cosmic.tags} data-slop-decoration><span>✧ SEAMLESS</span><span>✦ INFINITE</span><span>✧ NEXT-GEN</span></div>}</Arrival>
      </div>
      <div className={cosmic.workspacePanel} id="preview-workspace"><div className={cosmic.panelTop}><span>◈ ACTIVE TRANSMISSION</span><span>{quantity(specimen,state)}</span></div><Workspace specimen={specimen} state={state}/></div>
      {intensity >= 2 && <div className={cosmic.footer} data-slop-decoration><span>ORBITAL WORKSPACE • YOUR DATA IS REAL</span><span>✦ ✦ ✦</span><span>EST. RIGHT NOW</span></div>}
    </section>
  );
}

function Enterprise({ specimen, intensity, state }: Inner) {
  const c = copyFor(specimen);
  return (
    <section className={`${enterprise.stage} ${enterprise[`level${intensity}`]}`} data-layout="enterprise-suite" data-level={intensity}>
      <header className={enterprise.header}><div className={enterprise.mark}><span>◧</span> Stratum<span className={enterprise.brandLite}> / WORKSPACE</span></div><div className={enterprise.headerRight}><span>Productivity solutions</span><span className={enterprise.avatar}>S</span></div></header>
      <div className={enterprise.columns}>
        {intensity >= 2 && <aside className={enterprise.sidebar}><div className={enterprise.sidebarTitle}>MAIN MENU</div><span className={enterprise.active}><PanelsTopLeft size={15}/> Dashboard</span><span><CheckCheck size={15}/> Operations</span><span><Layers size={15}/> Documents</span>{intensity === 3 && <><div className={enterprise.sidebarTitle}>ENTERPRISE TOOLS</div><span><LockKeyhole size={15}/> Governance</span><span><Rocket size={15}/> Innovation Hub</span></>}</aside>}
        <div className={enterprise.main}>
          <div className={enterprise.breadcrumb}>Home <span>/</span> Workspace <span>/</span> {c.category}</div>
          {intensity === 3 && <div className={enterprise.ribbon} data-slop-decoration><Sparkles size={16}/> Introducing your next-generation, future-ready workspace <ArrowRight size={16}/></div>}
          <div className={enterprise.hero}><div><span className={enterprise.overline}>WORKSPACE OVERVIEW</span><h2>{intensity === 1 ? "Workspace" : intensity === 2 ? "Work smarter, every day." : "Elevate the way work gets done."}</h2><p>{intensity === 3 ? "Empowering modern teams with a holistic and intuitively seamless experience, one interaction at a time." : "A clear place for your work and content."}</p></div><span className={enterprise.status}>● ALL SYSTEMS NORMAL</span></div>
          {intensity >= 2 && <div className={enterprise.summary}><div><span>YOUR CONTENT</span><strong>{quantity(specimen,state)}</strong></div><div><span>WORKSPACE</span><strong>Personal</strong></div>{intensity === 3 && <div data-slop-decoration><span>EXPERIENCE LAYER</span><strong>Next-generation ✦</strong></div>}</div>}
          <div className={enterprise.panel}><div className={enterprise.panelHeading}><span>Workspace items</span><span>Updated this session</span></div><div id="preview-workspace"><Workspace specimen={specimen} state={state}/></div></div>
          {intensity === 3 && <div className={enterprise.footerWidgets} data-slop-decoration><div><span>✧ SEAMLESS INTEGRATION</span><h3>Built for the way you work.</h3><p>A completely unnecessary supporting panel.</p></div><div><span>◇ ENTERPRISE READINESS</span><h3>Everything in one place.</h3><p>Information architecture, but make it a lifestyle.</p></div></div>}
        </div>
      </div>
    </section>
  );
}

export function ArchetypePreview({ specimen, archetype, intensity, state }: VariantProps) {
  const props = { specimen, intensity, state };
  if (archetype === "generic-ai-saas") return <Purple {...props}/>;
  if (archetype === "glassy-startup") return <Glass {...props}/>;
  if (archetype === "violet-dashboard") return <Insight {...props}/>;
  if (archetype === "cosmic-ai") return <Cosmic {...props}/>;
  return <Enterprise {...props}/>;
}
