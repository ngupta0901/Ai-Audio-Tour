from __future__ import annotations

import asyncio
import time
import json
from collections.abc import Sequence

from rich.console import Console

from agents import Runner, RunResult, custom_span, gen_trace_id, trace

from agent import History, historical_agent
from agent import Culinary,culinary_agent
from agent import Culture,culture_agent
from agent import Architecture,architecture_agent
from agent import Planner, planner_agent
from agent import FinalTour, orchestrator_agent
from printer import Printer


class TourManager:
    """
    Orchestrates the full flow
    """

    def __init__(self) -> None:
        self.console = Console()
        self.printer = Printer(self.console)

    async def run(self, location: str, interests: list, duration: str, location_context: dict = None) -> str:
        """
        Generate tour text content for a given location.
        Returns the tour text without audio generation.
        """
        trace_id = gen_trace_id()
        with trace("Tour Research trace", trace_id=trace_id):
            self.printer.update_item(
                "trace_id",
                "View trace: https://platform.openai.com/traces/{}".format(trace_id),
                is_done=True,
                hide_checkmark=True,
            )
            self.printer.update_item("start", f"Starting tour research for {location}...", is_done=True)
            
            # Get plan based on selected interests
            planner = await self._get_plan(location, interests, duration)
            
            # Initialize research results
            research_results = {}
            
            # Calculate word limits based on duration
            # Assuming average speaking rate of 150 words per minute
            words_per_minute = 150
            total_words = int(duration) * words_per_minute
            words_per_section = total_words // len(interests)
            
            # Only research selected interests
            if "Architecture" in interests:
                research_results["architecture"] = await self._get_architecture(location, interests, words_per_section)
            
            if "History" in interests:
                research_results["history"] = await self._get_history(location, interests, words_per_section)
            
            if "Culinary" in interests:
                research_results["culinary"] = await self._get_culinary(location, interests, words_per_section)
            
            if "Culture" in interests:
                research_results["culture"] = await self._get_culture(location, interests, words_per_section)
            
            # Get final tour with only selected interests
            final_tour = await self._get_final_tour(
                location, 
                interests, 
                duration, 
                research_results,
                location_context
            )
            
            self.printer.update_item("final_report", "", is_done=True)
            self.printer.end()

        # Build final tour content based on selected interests
        sections = []
        
        # Add selected interest sections without headers
        if "Architecture" in interests:
            sections.append(final_tour.architecture)
        if "History" in interests:
            sections.append(final_tour.history)
        if "Culture" in interests:
            sections.append(final_tour.culture)
        if "Culinary" in interests:
            sections.append(final_tour.culinary)
        
        # Format final tour with natural transitions
        final = ""
        for i, content in enumerate(sections):
            if i > 0:
                final += "\n\n"  # Add spacing between sections
            final += content
            
        return final
    
    async def generate_text_tour(self, location: str, interests: list, duration: str, location_context: dict = None) -> str:
        """
        Generate only the text content for a tour.
        Alias for run() - kept for clarity in new workflow.
        """
        return await self.run(location, interests, duration, location_context)
        
    async def _get_plan(self, location: str, interests: list, duration: str) -> Planner:
        self.printer.update_item("Planner", f"Planning your tour of {location}...")
        result = await Runner.run(
            planner_agent, 
            "Location: {} Interests: {} Duration: {}".format(location, ', '.join(interests), duration)
        )
        self.printer.update_item(
            "Planner",
            "Completed planning",
            is_done=True,
        )
        return result.final_output_as(Planner)
    
    async def _get_history(self, location: str, interests: list, word_limit: int) -> History:
        self.printer.update_item("History", f"Researching historical highlights of {location}...")
        result = await Runner.run(
            historical_agent, 
            "Location: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Create engaging historical content for an audio tour of this specific location. Focus on interesting stories and personal connections. Make it conversational and include specific details that would be interesting to hear while walking. Include specific locations and landmarks where possible. The content should be approximately {} words when spoken at a natural pace.".format(location, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "History",
            "Completed history research",
            is_done=True,
        )
        return result.final_output_as(History)

    async def _get_architecture(self, location: str, interests: list, word_limit: int):
        self.printer.update_item("Architecture", f"Exploring architectural wonders of {location}...")
        result = await Runner.run(
            architecture_agent, 
            "Location: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Create engaging architectural content for an audio tour of this specific location. Focus on visual descriptions and interesting design details. Make it conversational and include specific buildings and their unique features. Describe what visitors should look for and why it matters. The content should be approximately {} words when spoken at a natural pace.".format(location, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "Architecture",
            "Completed architecture research",
            is_done=True,
        )
        return result.final_output_as(Architecture)
    
    async def _get_culinary(self, location: str, interests: list, word_limit: int):
        self.printer.update_item("Culinary", f"Discovering local flavors of {location}...")
        result = await Runner.run(
            culinary_agent, 
            "Location: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Create engaging culinary content for an audio tour of this specific location. Focus on local specialties, food history, and interesting stories about restaurants and dishes in this area. Make it conversational and include specific recommendations. Describe the flavors and cultural significance of the food. The content should be approximately {} words when spoken at a natural pace.".format(location, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "Culinary",
            "Completed culinary research",
            is_done=True,
        )
        return result.final_output_as(Culinary)
    
    async def _get_culture(self, location: str, interests: list, word_limit: int):
        self.printer.update_item("Culture", f"Exploring cultural highlights of {location}...")
        result = await Runner.run(
            culture_agent, 
            "Location: {} Interests: {} Word Limit: {} - {}\n\nInstructions: Create engaging cultural content for an audio tour of this specific location. Focus on local traditions, arts, and community life in this area. Make it conversational and include specific cultural venues and events. Describe the atmosphere and significance of cultural landmarks. The content should be approximately {} words when spoken at a natural pace.".format(location, ', '.join(interests), word_limit, word_limit + 20, word_limit)
        )
        self.printer.update_item(
            "Culture",
            "Completed culture research",
            is_done=True,
        )
        return result.final_output_as(Culture)
    
    async def _get_final_tour(self, location: str, interests: list, duration: float, research_results: dict, location_context: dict = None):
        self.printer.update_item("Final Tour", f"Creating your personalized tour of {location}...")
        
        # Build content sections based on selected interests
        content_sections = []
        for interest in interests:
            if interest.lower() in research_results:
                content_sections.append(research_results[interest.lower()].output)
        
        # Calculate total words based on duration
        # Assuming average speaking rate of 150 words per minute
        words_per_minute = 150
        total_words = int(duration) * words_per_minute
        
        # Build context string with location details
        context_info = f"Location being toured: {location}"
        if location_context and location_context.get("timestamp"):
            context_info += f"\nTour created: {location_context.get('timestamp', '')}"
        
        # Create the prompt with proper string formatting
        prompt = (
            "Location: {}\n"
            "Selected Interests: {}\n"
            "Total Tour Duration (in minutes): {}\n"
            "Target Word Count: {}\n"
            "Context: {}\n\n"
            "Content Sections:\n{}\n\n"
            "Instructions: Create a natural, conversational audio tour of {} that focuses only on the selected interests. "
            "Make it feel like a friendly guide walking alongside the visitor in this specific location, sharing interesting stories and insights. "
            "Use natural transitions between topics and maintain an engaging but relaxed pace. "
            "Include specific locations and landmarks in {} where possible. "
            "Add natural pauses and transitions as if walking between locations in this area. "
            "Use phrases like 'as we walk through {}', 'look to your left', 'notice how', etc. "
            "Make it interactive and engaging, as if the guide is actually there with the visitor in {}. "
            "Start with a warm welcome to {} and end with a natural closing thought about this location. "
            "The total content should be approximately {} words when spoken at a natural pace of 150 words per minute. "
            "This will ensure the tour lasts approximately {} minutes."
        ).format(
            location,
            ', '.join(interests),
            duration,
            total_words,
            context_info,
            '\n\n'.join(content_sections),
            location,
            location,
            location,
            location,
            location,
            total_words,
            duration
        )
        
        result = await Runner.run(
            orchestrator_agent,
            prompt
        )
        
        self.printer.update_item(
            "Final Tour",
            "Completed Final Tour Guide Creation",
            is_done=True,
        )
        return result.final_output_as(FinalTour)