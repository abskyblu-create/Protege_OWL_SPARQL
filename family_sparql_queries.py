"""
Family Ontology - SPARQL Query Execution Script
This script loads the family_lab.owl ontology and executes all SPARQL queries
"""

from rdflib import Graph, Namespace
from rdflib.plugins.sparql import prepareQuery

# Load the ontology
print("="*60)
print("Loading Family Ontology...")
print("="*60)

g = Graph()
g.parse("family_lab.owl", format="xml")

print(f"Ontology loaded successfully!")
print(f"Total triples: {len(g)}")
print()

# Define namespaces
ns = Namespace("http://www.owl-ontologies.com/unnamed.owl#")

# Helper function to execute and display query results
def execute_query(query_name, query_string):
    print("="*60)
    print(f"{query_name}")
    print("="*60)
    
    try:
        results = g.query(query_string)
        
        if len(results) == 0:
            print("No results found.")
        else:
            for i, row in enumerate(results, 1):
                print(f"{i}. {row}")
        
        print(f"\nTotal results: {len(results)}")
        
    except Exception as e:
        print(f"Error executing query: {e}")
    
    print()

# Define all queries
queries = {
    # FIRST GROUP - BASIC QUERIES
    "Query 1: How old is Peter?": """
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?age
        WHERE {
          :Peter :age ?age .
        }
    """,
    
    "Query 2: Who are Sylvie's parents?": """
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?parent
        WHERE {
          :Sylvie :isChildOf ?parent .
        }
    """,
    
    "Query 3: Women over 30?": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?woman ?age
        WHERE {
          ?woman rdf:type :Female .
          ?woman :age ?age .
          FILTER (?age > 30)
        }
    """,
    
    "Query 4: All Persons?": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?person
        WHERE {
          ?person rdf:type :Person .
        }
    """,
    
    # SECOND GROUP - CLASS INSTANCE QUERIES
    "Query 5: List all instances of Son": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?son
        WHERE {
          ?son rdf:type :Son .
        }
    """,
    
    "Query 6: List all instances of Daughter": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?daughter
        WHERE {
          ?daughter rdf:type :Daughter .
        }
    """,
    
    "Query 7: List all instances of Parent": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?parent
        WHERE {
          ?parent rdf:type :Parent .
        }
    """,
    
    "Query 8: List all instances of Father": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?father
        WHERE {
          ?father rdf:type :Father .
        }
    """,
    
    "Query 9: List all instances of Mother": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?mother
        WHERE {
          ?mother rdf:type :Mother .
        }
    """,
    
    "Query 10: List all instances of Grandmother": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?grandmother
        WHERE {
          ?grandmother rdf:type :Grandmother .
        }
    """,
    
    "Query 11: List all instances of Grandfather": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?grandfather
        WHERE {
          ?grandfather rdf:type :Grandfather .
        }
    """,
    
    "Query 12: List all instances of Brother": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?brother
        WHERE {
          ?brother rdf:type :Brother .
        }
    """,
    
    "Query 13: List all instances of Sister": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?sister
        WHERE {
          ?sister rdf:type :Sister .
        }
    """,
    
    # THIRD GROUP - COMPLEX QUERIES
    "Query 14: Children of Peter (name, age)": """
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?childName ?childAge
        WHERE {
          :Peter :isParentOf ?child .
          ?child :name ?childName .
          ?child :age ?childAge .
        }
    """,
    
    "Query 15: Persons whose father is over 40": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?person ?personName ?father ?fatherAge
        WHERE {
          ?person :isChildOf ?father .
          ?father rdf:type :Male .
          ?father :age ?fatherAge .
          ?person :name ?personName .
          FILTER (?fatherAge > 40)
        }
    """,
    
    "Query 16: French citizens (show spouse if married)": """
        PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?person ?personName ?spouse ?spouseName
        WHERE {
          ?person :nationality "French"^^xsd:string .
          ?person :name ?personName .
          OPTIONAL {
            ?person :isMarriedWith ?spouse .
            ?spouse :name ?spouseName .
          }
        }
    """,
    
    "Query 17: Who is brother of someone?": """
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?brother ?sibling
        WHERE {
          ?brother :isBrotherOf ?sibling .
        }
    """,
    
    "Query 18: Who is daughter of someone?": """
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?daughter ?parent
        WHERE {
          ?daughter :isDaughterOf ?parent .
        }
    """,
    
    "Query 19: Who is uncle of someone?": """
        PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?uncle ?nephew
        WHERE {
          ?uncle rdf:type :Uncle .
          ?uncle :isBrotherOf ?parent .
          ?parent :isParentOf ?nephew .
        }
    """,
    
    "Query 20: Who is married?": """
        PREFIX : <http://www.owl-ontologies.com/unnamed.owl#>
        SELECT ?person1 ?person2
        WHERE {
          ?person1 :isMarriedWith ?person2 .
        }
    """
}

# Execute all queries
print("\n" + "="*60)
print("EXECUTING ALL SPARQL QUERIES")
print("="*60 + "\n")

for query_name, query_string in queries.items():
    execute_query(query_name, query_string)

print("="*60)
print("ALL QUERIES EXECUTED SUCCESSFULLY!")
print("="*60)
