from langgraph.graph import StateGraph, END
from app.graph.state import VideoState

from app.graph.nodes.tts import generate_voice
from app.graph.nodes.animate import animate_image
from app.graph.nodes.render import render_video
from app.graph.nodes.evaluate_image import evaluate_image

workflow = StateGraph(VideoState)

workflow.add_node("evaluate_image", evaluate_image)
workflow.add_node("tts", generate_voice)
workflow.add_node("animate", animate_image)
workflow.add_node("render", render_video)

workflow.set_entry_point("evaluate_image")

workflow.add_edge("evaluate_image", "tts")
workflow.add_edge("tts", "animate")
workflow.add_edge("animate", "render")
workflow.add_edge("render", END)

app_graph = workflow.compile()