import { ShieldCheck, AlertTriangle, Clock, XCircle } from "lucide-react";
function RiskCard({ result }) {
  const config = {
    safe:{title:"Safe",description:"Your connection has a comfortable transfer buffer.",icon:ShieldCheck},
    careful:{title:"Not Sure",description:"The latest train information is outdated. Verify before travelling.",icon:Clock},
    unknown:{title:"Not Sure",description:"No fresh update is available. Please verify the train status.",icon:AlertTriangle},
    risk:{title:"At Risk",description:"Only a few minutes remain for your platform transfer.",icon:AlertTriangle},
    missed:{title:"Likely to Miss",description:"The connection buffer is exhausted. Consider the suggested alternative.",icon:XCircle}
  };
  const current=config[result?.status||"unknown"]; const Icon=current.icon;
  return <section className={`risk-card risk-${result?.status||"unknown"}`}>
    <div className="risk-top">CONNECTION STATUS <span>● DEMO</span></div>
    <div className="risk-icon"><Icon size={34}/></div><h2>{current.title}</h2>
    <p>{result?.reason||current.description}</p>
    <div className="spare-time"><strong>{result?.spareTime??"--"}</strong><span>MINUTES BUFFER</span></div>
    <div className="risk-foot">{result?`Latest update: ${result.updateAge} minutes ago`:"Enter your journey to calculate risk."}</div>
  </section>;
}
export default RiskCard;
