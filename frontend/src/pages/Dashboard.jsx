import {
    FileText,
    MessageCircle,
    Activity,
    Upload,
    ArrowRight,
    Clock,
    ShieldCheck,
    Sparkles,
    HeartPulse,
    TrendingUp
} from "lucide-react";

import { Link } from "react-router-dom";
import "./Dashboard.css";

function Dashboard() {
    return (
        <div className="dashboard">

            {/* Welcome Banner */}
            <section className="welcome-banner">
                <div className="welcome-content">
                    <span className="welcome-badge">
                        <ShieldCheck size={16} />
                        Trusted Healthcare Companion
                    </span>

                    <h1>
                        Your Health, <span>Simplified.</span>
                    </h1>

                    <p>
                        Your medical information, AI assistance,
                        and healthcare journey — all in one place.
                    </p>

                    <Link to="/documents" className="welcome-button">
                        Explore Your Health
                        <ArrowRight size={18} />
                    </Link>
                </div>

                <div className="welcome-visual">
                    <div className="visual-circle">
                        <HeartPulse size={90} />
                    </div>
                    <div className="visual-sparkle">
                        <Sparkles size={30} />
                    </div>
                </div>
            </section>


            {/* Overview Cards */}
            <section className="overview-cards">

                <div className="overview-card documents-card">
                    <div className="card-top">
                        <div className="card-icon blue">
                            <FileText size={25} />
                        </div>
                        <TrendingUp size={22} className="trend-icon" />
                    </div>

                    <h2>05</h2>
                    <h3>Documents</h3>
                    <p>Medical reports uploaded</p>
                </div>

                <div className="overview-card conversations-card">
                    <div className="card-top">
                        <div className="card-icon purple">
                            <MessageCircle size={25} />
                        </div>
                        <TrendingUp size={22} className="trend-icon" />
                    </div>

                    <h2>12</h2>
                    <h3>Conversations</h3>
                    <p>Questions asked</p>
                </div>

                <div className="overview-card assistant-card">
                    <div className="card-top">
                        <div className="card-icon green">
                            <Activity size={25} />
                        </div>
                        <ShieldCheck size={22} className="trend-icon" />
                    </div>

                    <h2>Active</h2>
                    <h3>AI Assistant</h3>
                    <p>Ready to assist you</p>
                </div>

            </section>


            {/* Quick Actions */}
            <section className="dashboard-section">

                <div className="section-heading">
                    <h2>
                        <Sparkles size={21} />
                        Quick Actions
                    </h2>
                </div>

                <div className="quick-actions">

                    <Link to="/documents" className="action-card upload-action">
                        <div className="action-icon">
                            <Upload size={25} />
                        </div>

                        <h3>Upload Documents</h3>
                        <p>Add your medical reports securely.</p>

                        <span>
                            Upload Now <ArrowRight size={16} />
                        </span>
                    </Link>

                    <Link to="/chat" className="action-card chat-action">
                        <div className="action-icon">
                            <MessageCircle size={25} />
                        </div>

                        <h3>Ask AI Assistant</h3>
                        <p>Get answers about your medical reports.</p>

                        <span>
                            Start Chat <ArrowRight size={16} />
                        </span>
                    </Link>

                </div>
            </section>


            {/* Bottom Section */}
            <section className="dashboard-bottom">

                {/* Recent Documents */}
                <div className="recent-documents-section">

                    <div className="section-heading">
                        <h2>
                            <FileText size={21} />
                            Recent Documents
                        </h2>

                        <Link to="/documents">
                            View All <ArrowRight size={15} />
                        </Link>
                    </div>

                    <div className="recent-documents">

                        <div className="document-item">
                            <div className="document-icon">
                                <FileText size={22} />
                            </div>

                            <div className="document-info">
                                <h4>Blood Test Report.pdf</h4>
                                <p>
                                    <Clock size={13} />
                                    Recently uploaded
                                </p>
                            </div>

                            <span className="document-status">
                                Uploaded
                            </span>
                        </div>

                        <div className="document-item">
                            <div className="document-icon">
                                <FileText size={22} />
                            </div>

                            <div className="document-info">
                                <h4>Medical Report.pdf</h4>
                                <p>
                                    <Clock size={13} />
                                    Recently uploaded
                                </p>
                            </div>

                            <span className="document-status">
                                Uploaded
                            </span>
                        </div>

                    </div>
                </div>


                {/* AI Assistant Banner */}
                <div className="ai-assistant-banner">

                    <Sparkles size={25} />

                    <h2>Meet Your AI Assistant</h2>

                    <p>
                        Have questions about your medical reports?
                        Let AI help you understand your documents.
                    </p>

                    <Link to="/chat">
                        Start Conversation
                        <ArrowRight size={17} />
                    </Link>

                    <div className="assistant-decoration">
                        <MessageCircle size={75} />
                    </div>

                </div>

            </section>

        </div>
    );
}

export default Dashboard;