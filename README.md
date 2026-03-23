# Family Ontology Lab - TP3
## Web Data Mining Assignment

This repository contains all deliverables for the Family Ontology lab assignment.

---

## 📁 Files Included

### 1. `family_lab.owl` 
The completed Family Ontology with:
- Complete class hierarchy
- Necessary & Sufficient conditions for automatic classification
- Disjoint class axioms
- Property characteristics (Symmetric, Transitive, Inverse, Functional)
- 13 family member individuals with relationships

### 2. `SPARQL_Queries.txt`
Contains all 20 SPARQL queries organized in three groups:
- Basic queries (4)
- Class instance queries (9)
- Complex queries (7)

### 3. `family_sparql_queries.py`
Python script that:
- Loads the family_lab.owl ontology
- Executes all SPARQL queries
- Displays formatted results

### 4. `Lab_Report.txt`
Comprehensive report covering:
- Part 1: Pizza Ontology training overview
- Part 2: Family Ontology development details
- Part 3: SPARQL queries explanation
- Part 4: Python implementation
- Observations and reasoning analysis
- Why Brother/Sister instances aren't inferred
- Conclusions

---

## 🚀 Getting Started

### Prerequisites

1. **Protégé** (for viewing/editing the ontology)
   - Download from: https://protege.stanford.edu/
   - Open `family_lab.owl` in Protégé
   - Use Pellet reasoner for inference

2. **Python 3.7+** (for running SPARQL queries)
   ```bash
   python --version
   ```

### Installation

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📖 Usage

### Viewing the Ontology in Protégé

1. Open Protégé
2. File → Open → Select `family_lab.owl`
3. Navigate to "Classes" tab to see class hierarchy
4. Navigate to "Object Properties" tab to see relationships
5. Navigate to "Individuals" tab to see all family members

### Running the Reasoner

1. In Protégé: Reasoner → Pellet
2. Click "Start reasoner"
3. Check "Inferred class hierarchy"
4. View inferred instances under each class

### Running SPARQL Queries in Protégé

1. Install SnapSPARQL plugin:
   - File → Check for plugins
   - Install SnapSPARQL
2. Window → Tabs → SnapSPARQL
3. Copy queries from `SPARQL_Queries.txt`
4. Execute and view results

### Running Python Script

```bash
python family_sparql_queries.py
```

This will:
- Load the ontology
- Execute all 20 queries
- Display results in the console

---

## 📊 Expected Results

### Inferred Classifications (After Running Pellet Reasoner)

- **Fathers**: Peter, Thomas, John
- **Mothers**: Marie, Alex, Sylvie
- **Sons**: Thomas, Paul, Pedro, Tom, Michael
- **Daughters**: Sylvie, Chloe, Claude
- **Grandfather**: Peter
- **Grandmother**: Marie
- **Uncle**: (Requires explicit isBrotherOf assertions)
- **Brother**: None (requires SWRL rules)
- **Sister**: None (requires SWRL rules)

### Sample SPARQL Results

**Query: How old is Peter?**
```
Result: 70
```

**Query: Who are Sylvie's parents?**
```
Results:
1. Peter
2. Marie
```

**Query: Women over 30?**
```
Results:
1. Marie (age: 69)
```

---

## ⚠️ Important Notes

### Why Brother/Sister Instances Are Not Inferred

OWL reasoners CANNOT automatically infer sibling relationships from common parents because:

1. **OWL uses Open World Assumption (OWA)**
   - Cannot assume siblings just because they share parents

2. **Requires explicit relationships or SWRL rules**
   - Need SWRL rule: "If X and Y have same parent and X ≠ Y, then X isSiblingOf Y"
   - Or manually assert: "Thomas isBrotherOf Paul"

3. **Solution Options:**
   - Add SWRL rules in Protégé
   - Manually assert sibling relationships
   - Use external reasoning engine with custom rules

### SPARQL Query Considerations

- The Python script queries **asserted data only**
- For inferred data, must materialize reasoner output first
- Or use owlready2 with integrated reasoning
- Or use SPARQL endpoint with reasoning support

---

## 🛠️ Troubleshooting

### Python Script Issues

**Problem**: Module not found
```bash
pip install rdflib
```

**Problem**: File not found
- Ensure you're running the script from the TP3 directory
- Or update the file path in the script

### Protégé Issues

**Problem**: Reasoner not working
- Ensure Pellet plugin is installed
- Restart Protégé
- Check for ontology inconsistencies

**Problem**: No inferred instances showing
- Click "Start reasoner"
- Check "Synchronize reasoner"
- Switch to "Inferred" view in Classes tab

---

## 📚 Key Concepts Covered

### OWL Concepts
- Classes and Class Hierarchy
- Necessary vs. Necessary & Sufficient Conditions
- Disjoint Classes
- Object Properties
- Data Properties
- Property Characteristics (Symmetric, Transitive, Inverse, Functional)
- Restrictions (someValuesFrom, allValuesFrom)

### Reasoning
- Automatic Classification
- Consistency Checking
- Open World Assumption
- Class Inference

### Semantic Web
- RDF/OWL
- SPARQL Queries
- Pattern Matching
- Ontology-based Data Access

---

## 📝 Assignment Structure

### Part 1: Pizza Ontology
- Training only (not submitted)
- Learning OWL basics with Pizza example

### Part 2: Family Ontology ✅
- Complete ontology with axioms
- Add individuals
- Run reasoner
- Analyze results

### Part 3: SPARQL Queries ✅
- 20 queries covering various patterns
- Basic, class instance, and complex queries

### Part 4: Python Implementation ✅
- Automated query execution
- Results display

---

## 🎓 Learning Outcomes

After completing this lab, you should understand:

1. How to model real-world domains using OWL
2. How logical axioms enable automatic reasoning
3. The difference between necessary and sufficient conditions
4. Why some inferences require additional rules beyond OWL
5. How to query semantic data using SPARQL
6. How to integrate ontologies with programming languages

---

## 📞 Support

For questions about:
- **Ontology structure**: Review Lab_Report.txt Section 3
- **Reasoning issues**: Review Lab_Report.txt Section 6
- **SPARQL queries**: Review SPARQL_Queries.txt
- **Python errors**: Check requirements.txt and installation steps

---

## ✅ Deliverables Checklist

- [x] family_lab.owl (Complete ontology)
- [x] SPARQL_Queries.txt (All queries)
- [x] family_sparql_queries.py (Python script)
- [x] Lab_Report.txt (Comprehensive report)
- [x] README.md (This file)
- [x] requirements.txt (Python dependencies)

---

**Completed by**: Ankit Bhatt
**Date**: February 17, 2026  
**Course**: Web Data Mining  
**Assignment**: TP3 - Family Ontology Lab
