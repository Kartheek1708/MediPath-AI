import api from "../services/api";
import { useState, useEffect } from "react";

import {
    FileText,
    Upload,
    Search,
    Filter,
    Eye,
    Trash2,
    Clock,
    FileCheck,
    FolderOpen
} from "lucide-react";

import "./Documents.css";

function Documents() {

    const [searchTerm, setSearchTerm] = useState("");
    const [selectedFilter, setSelectedFilter] = useState("All");
    const [uploading, setUploading] = useState(false);
    const [uploadMessage, setUploadMessage] = useState("");
    const [documents, setDocuments] = useState([]);

    const fetchDocuments = async () => {
    try {
        const response = await api.get("/api/v1/documents");

        const formattedDocuments = response.data.documents.map((doc) => ({
            id: doc.id,
            name: doc.filename,
            type: doc.category,
            documentType: doc.document_type,
            date: new Date(doc.upload_date * 1000).toLocaleDateString(),
            size: `${(doc.size / (1024 * 1024)).toFixed(2)} MB`
        }));

        setDocuments(formattedDocuments);

    } catch (error) {
        console.error("FETCH DOCUMENTS ERROR:", error);
    }
    };

    useEffect(() => {
        fetchDocuments();
    }, []);


    const handleUpload = async (file) => {
        if (!file) return;

        setUploading(true);
        setUploadMessage("");

        try {
            const formData = new FormData();
            formData.append("file", file);

            const response = await api.post(
                "/api/v1/documents/upload",
                formData
            );

            setUploadMessage("PDF uploaded successfully!");
            await fetchDocuments();
        } catch (error) {
            console.error("UPLOAD ERROR:", error);

            setUploadMessage(
                error.response?.data?.detail || "Upload failed!"
            );
        } finally {
            setUploading(false);
        }
    };

    const handleView = async (id) => {
        try {
            const response = await api.get(
                `/api/v1/documents/${id}/view`,
                {
                    responseType: "blob"
                }
            );

            const pdfBlob = new Blob(
                [response.data],
                { type: "application/pdf"}
            );

            const pdfUrl = URL.createObjectURL(pdfBlob);

            window.open(pdfUrl, "_blank");

        } catch (error) {
            console.error("VIEW PDF ERROR:", error);
            alert("Unable to open PDF!")
        }
    };

    const handleDelete = async (id) => {
        try {
            await api.delete(`/api/v1/documents/${id}`);

            await fetchDocuments();

            alert("Document deleted successfully!");
        } catch (error) {
            console.error("DELETE ERROR:", error);
            alert(
                error.response?.data?.detail || "Unable to delete document!"
            );
        }
    };

    const filteredDocuments = documents.filter((doc) => {
        const matchesSearch = doc.name.toLowerCase().includes(searchTerm.toLowerCase());
        
        const matchesFilter = selectedFilter === "All" || doc.type === selectedFilter;

        return matchesSearch && matchesFilter;

    });

    return (
        <div className="documents-page">

            {/* Header */}
            <div className="documents-header">
                <div>
                    <h1>My Documents</h1>
                    <p>Manage and organize your medical records securely.</p>
                </div>

                <div className="document-count">
                    <FileCheck size={20} />
                    <span>{documents.length} Documents</span>
                </div>
            </div>


            {/* Upload Section */}
            <div className="upload-section">

                <div className="upload-icon">
                    <Upload size={30} />
                </div>

                <h2>Upload Medical Documents</h2>

                <p>
                    Keep all your medical reports in one secure place.
                </p>

                <label className="upload-button">
                    <Upload size={18} />
                    Choose PDF Files
                    <input
                        type="file"
                        accept=".pdf,application/pdf"
                        hidden
                        onChange={(e) => handleUpload(e.target.files[0])}
                    />
                </label>

                {uploading && (
                    <p className="upload-status">
                        Uploading your medical document...
                    </p>
                )}

                {uploadMessage && (
                    <p className="upload-status">
                        {uploadMessage}
                    </p>
                )}

                <span className="upload-hint">
                    PDF files only · Maximum 10 MB
                </span>

            </div>


            {/* Search and Filter */}
            <div className="documents-toolbar">

                <div className="document-search">
                    <Search size={19} />

                    <input
                        type="text"
                        placeholder="Search medical documents..."
                        value={searchTerm}
                        onChange={(e) => setSearchTerm(e.target.value)}
                    />
                </div>

                <div className="document-filter">
                    <Filter size={18} />

                    <select
                        value={selectedFilter}
                        onChange={(e) => setSelectedFilter(e.target.value)}
                    >
                        <option value="All">All Documents</option>
                        <option value="Lab Report">Lab Reports</option>
                        <option value="Medical Report">Medical Reports</option>
                        <option value="Scan Report">Scan Reports</option>
                    </select>
                </div>

            </div>


            {/* Documents List */}
            <div className="documents-list-section">

                <div className="documents-list-heading">
                    <h2>All Medical Records</h2>
                    <span>{filteredDocuments.length} Results</span>
                </div>

                <div className="documents-grid">

                    {filteredDocuments.length > 0 ? (

                        filteredDocuments.map((doc) => (

                            <div className="document-card" key={doc.id}>

                                <div className="document-card-top">

                                    <div className="pdf-icon">
                                        <FileText size={27} />
                                    </div>

                                    <span className="pdf-badge">
                                        PDF
                                    </span>

                                </div>

                                <h3>{doc.name}</h3>

                                <span className="document-type">
                                    {doc.type}
                                </span>

                                <div className="document-meta">
                                    <span>
                                        <Clock size={14} />
                                        {doc.date}
                                    </span>

                                    <span>{doc.size}</span>
                                </div>

                                <div className="document-card-actions">

                                    <button className="view-button"
                                    onClick={() => handleView(doc.id)}
                                    >
                                        <Eye size={16} />
                                        View
                                    </button>

                                    <button
                                        className="delete-button"
                                        onClick={() => handleDelete(doc.id)}
                                    >
                                        <Trash2 size={16} />
                                    </button>

                                </div>

                            </div>

                        ))

                    ) : (

                        <div className="documents-empty">
                            <FolderOpen size={45} />
                            <h3>No documents found</h3>
                            <p>Try changing your search or filter.</p>
                        </div>

                    )}

                </div>

            </div>

        </div>
    );
}

export default Documents;