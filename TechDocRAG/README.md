# TechDocRAG: Intelligent Document Parsing and Reasoning System

A production-ready hybrid RAG system combining rule-based extraction with neural reasoning for enterprise document intelligence.

## 🎯 Key Features

- **Hybrid Architecture**: Rule-based + RAG for optimal accuracy
- **Multi-Document Reasoning**: Cross-document synthesis and validation
- **Numeric Reasoning**: Integrated calculation engine for business logic
- **Explainable AI**: Confidence scores + source attribution
- **Privacy-First**: On-premises deployment with PII masking
- **Domain Agnostic**: Finance, Legal, HR, Healthcare support

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    TechDocRAG Pipeline                      │
├─────────────────────────────────────────────────────────────┤
│ Input: PDF, Images, DOCX → OCR & Processing                 │
│ ↓                                                           │
│ Preprocessing & Chunking → Semantic segmentation            │
│ ↓                                                           │
│ Knowledge Storage → Vector DB + Keyword Index               │
│ ↓                                                           │
│ Query Processing → Intent analysis + Parameter extraction   │
│ ↓                                                           │
│ Hybrid Retrieval → BM25 + Embeddings fusion                 │
│ ↓                                                           │
│ Reasoning Engine → Rule-based + LLM + Calculations          │
│ ↓                                                           │
│ Multi-Document Aggregation → Cross-document synthesis       │
│ ↓                                                           │
│ Output: Answer + Confidence + Sources + Explanation         │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

```bash
# Setup
pip install -r requirements.txt
python setup.py install

# Basic Usage
from techdocrag import DocumentProcessor, QueryEngine

# Process document
processor = DocumentProcessor()
result = processor.process('invoice.pdf', doc_type='invoice')

# Query system
engine = QueryEngine()
response = engine.query(
    "What is the total amount due?",
    doc_ids=[result.doc_id]
)

print(f"Answer: {response.answer}")
print(f"Confidence: {response.confidence}")
print(f"Sources: {response.sources}")
```

## 📁 Project Structure

```
TechDocRAG/
├── techdocrag/                 # Core package
│   ├── core/                   # Core components
│   ├── processing/             # Document processing
│   ├── retrieval/              # Hybrid retrieval system
│   ├── reasoning/              # Reasoning engine
│   ├── explainability/         # Confidence & explanations
│   └── utils/                  # Utilities
├── tests/                      # Test suite
├── data/                       # Sample datasets
├── configs/                    # Configuration files
├── scripts/                    # Utility scripts
├── frontend/                   # UI components
└── docs/                       # Documentation
```

## 🎯 Performance Targets

- **Accuracy**: >95% structured fields, >90% unstructured
- **Speed**: <3s single-doc, <10s multi-doc queries
- **Throughput**: 500+ queries/minute
- **Explainability**: 100% source attribution

## 📊 Supported Document Types

- **Finance**: Invoices, Purchase Orders, Contracts
- **HR**: Resumes, Job Descriptions, Employee Records
- **Legal**: Agreements, Compliance Documents, Case Files
- **Healthcare**: Patient Records, Clinical Notes, Lab Reports

## 🔬 Research Contributions

1. **Hybrid Architecture Innovation**: First comprehensive evaluation of rule-based + RAG
2. **Multi-Document Reasoning**: Novel cross-document synthesis approach
3. **Integrated Numeric Reasoning**: Seamless calculation engine integration
4. **Explainable Document AI**: Multi-layered confidence framework
5. **Privacy-Preserving Intelligence**: Enterprise-grade on-premises solution

## 📝 License

MIT License - See LICENSE file for details
