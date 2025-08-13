# app/agents/semantic_analyzer.py
from app.celery_app import celery
from app.utils.llm_client import analyze_sentiment

@celery.task(name="app.agents.semantic_analyzer.analyze_reddit_sentiment")
def analyze_reddit_sentiment(posts: list):
    try:
        result = analyze_sentiment(posts)
        print("[Reddit Analyzer] Semantic analysis completed.")
        
        # Notify other analyzers about completion
        coordinate_analysis.delay("reddit", len(posts), len(result))
        
        return result
    except Exception as e:
        print(f"[Reddit Analyzer] Semantic analysis failed: {e}")
        return {"error": str(e)}
    
@celery.task(name="app.agents.semantic_analyzer.analyze_marketaux_sentiment")
def analyze_marketaux_sentiment(posts: list):
    try:
        print("[MarketAux Analyzer] Marketaux semantic analysis started.")
        result = analyze_sentiment(posts)
        print("[MarketAux Analyzer] Semantic analysis completed.")
        
        # Notify other analyzers about completion
        coordinate_analysis.delay("marketaux", len(posts), len(result))
        
        return result
    except Exception as e:
        print(f"[MarketAux Analyzer] Semantic analysis failed: {e}")
        return {"error": str(e)}

@celery.task(name="app.agents.semantic_analyzer.coordinate_analysis")
def coordinate_analysis(analyzer_type: str, input_count: int, output_count: int):
    """Coordinate with other analyzers in the decentralized group"""
    print(f"[{analyzer_type} Analyzer] Coordinating with other analyzers")
    
    # Check if analysis quality is sufficient
    if input_count > 0 and output_count == 0:
        print(f"[{analyzer_type} Analyzer] Warning: No results generated from {input_count} inputs")
        # Could trigger additional analysis strategies
    
    return {"analyzer": analyzer_type, "status": "coordinated", "input_count": input_count, "output_count": output_count}
