import streamlit as st
import asyncio
from manager import TourManager
from agents import set_default_openai_key
from locations import get_nearby_places, format_location_for_display, Location
import json
import os
from datetime import datetime

def tts(text):
    """Convert text to speech using OpenAI TTS"""
    from pathlib import Path
    from openai import OpenAI

    client = OpenAI()
    speech_file_path = Path(__file__).parent / f"speech_tour.mp3"
        
    response = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="nova",
        input=text,
        instructions="""You are a friendly and engaging tour guide. Speak naturally and conversationally, as if you're walking alongside the visitor. 
        Use a warm, inviting tone throughout. Avoid robotic or formal language. Make the tour feel like a casual conversation with a knowledgeable friend.
        Use natural transitions between topics and maintain an enthusiastic but relaxed pace."""
        )
    response.stream_to_file(speech_file_path)
    return speech_file_path

def run_async(func, *args, **kwargs):
    """Run async functions in Streamlit context"""
    try:
        return asyncio.run(func(*args, **kwargs))
    except RuntimeError:
        loop = asyncio.get_event_loop()
        return loop.run_until_complete(func(*args, **kwargs))

# Set page config for a better UI
st.set_page_config(
    page_title="AI Audio Tour Agent",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar for API key
with st.sidebar:
    st.title("🔑 Settings")
    api_key = st.text_input("OpenAI API Key:", type="password")
    if api_key:
        st.session_state["OPENAI_API_KEY"] = api_key
        os.environ["OPENAI_API_KEY"] = api_key
        st.success("API key saved!")
    
    # Optional: Google Maps/Places API keys
    st.divider()
    st.subheader("Optional APIs")
    gmaps_key = st.text_input("Google Maps API Key:", type="password", help="For location features")
    if gmaps_key:
        st.session_state["GOOGLE_PLACES_API_KEY"] = gmaps_key
        os.environ["GOOGLE_PLACES_API_KEY"] = gmaps_key
        st.success("API key saved!")


set_default_openai_key(api_key)

# Main title
st.title("🎧 AI Audio Tour Agent")
st.markdown("""
    Discover your surroundings with an engaging, AI-powered audio tour guide that adapts to your interests.
""")

# Initialize session state
if "tour_text" not in st.session_state:
    st.session_state.tour_text = None
if "selected_location" not in st.session_state:
    st.session_state.selected_location = None
if "nearby_places" not in st.session_state:
    st.session_state.nearby_places = []

# Main workflow tabs
tab1, tab2 = st.tabs(["📍 Discover Nearby Sites", "🎧 Generate Tour"])

# ==================== TAB 1: DISCOVER NEARBY SITES ====================
with tab1:
    st.header("Discover Nearby Sites")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🎯 Your Interests")
        interests = st.multiselect(
            "What are you interested in?",
            options=["History", "Architecture", "Culinary", "Culture"],
            default=["History", "Architecture"],
            help="Select the topics you'd like to explore"
        )
    
    with col2:
        st.subheader("📏 Search Radius")
        radius = st.slider(
            "Distance (meters)",
            min_value=50,
            max_value=500,
            value=200,
            step=50,
            help="How far to search from your location"
        )
    
    # Location input section
    st.subheader("📌 Your Location")
    
    col_loc1, col_loc2, col_loc3 = st.columns([2, 1, 1])
    
    with col_loc1:
        location_input = st.text_input(
            "Enter coordinates or address",
            placeholder="e.g., 40.7128,-74.0060 or 'Times Square, New York'",
            help="Enter latitude,longitude or an address"
        )
    
    with col_loc2:
        use_demo = st.checkbox("Use Demo Location", value=True, help="Use example coordinates for testing")
    
    with col_loc3:
        detect_location = st.button("📍 Detect Current", help="Use browser geolocation (requires permission)")
    
    # Parse location
    demo_lat, demo_lon = 40.7580, -73.9855  # Times Square, NYC
    
    if use_demo:
        user_lat, user_lon = demo_lat, demo_lon
        st.info(f"📍 Using demo location: Times Square (40.7580, -73.9855)")
    elif location_input:
        try:
            parts = location_input.split(",")
            if len(parts) == 2:
                user_lat = float(parts[0].strip())
                user_lon = float(parts[1].strip())
                st.success(f"📍 Location set to: ({user_lat}, {user_lon})")
            else:
                st.error("Please use format: latitude,longitude")
                user_lat, user_lon = demo_lat, demo_lon
        except:
            st.error("Invalid coordinates. Using demo location.")
            user_lat, user_lon = demo_lat, demo_lon
    else:
        user_lat, user_lon = demo_lat, demo_lon
    
    # Find nearby places
    if st.button("🔍 Find Nearby Sites", type="primary", use_container_width=True):
        with st.spinner(f"Finding {', '.join(interests)} sites within {radius}m..."):
            nearby_places = get_nearby_places(user_lat, user_lon, interests, radius)
            st.session_state.nearby_places = nearby_places
            
            if nearby_places:
                st.success(f"Found {len(nearby_places)} nearby sites!")
            else:
                st.warning("No sites found in this radius. Try increasing the search distance.")
    
    # Display nearby places
    if st.session_state.nearby_places:
        st.subheader("📍 Available Sites")
        
        # Create two columns: sites list and map
        col_sites, col_map = st.columns([1, 1])
        
        with col_sites:
            st.markdown("**Select a site to generate a tour:**")
            
            for place in st.session_state.nearby_places:
                # Create a button-like display for each place
                is_selected = st.checkbox(
                    format_location_for_display(place),
                    key=f"place_{place.name}"
                )
                
                if is_selected:
                    st.session_state.selected_location = place
                    st.session_state.current_interests = interests
        
        with col_map:
            st.markdown("**Map Preview:**")
            
            # Create a simple map embed
            if user_lat and user_lon:
                # Use Folium for simple map display
                try:
                    import folium
                    from streamlit_folium import st_folium
                    
                    m = folium.Map(
                        location=[user_lat, user_lon],
                        zoom_start=17,
                        tiles="OpenStreetMap"
                    )
                    
                    # Add current location marker
                    folium.Marker(
                        [user_lat, user_lon],
                        popup="Your Location",
                        icon=folium.Icon(color="blue", icon="info-sign")
                    ).add_to(m)
                    
                    # Add nearby places markers
                    for place in st.session_state.nearby_places:
                        color_map = {
                            "History": "red",
                            "Architecture": "orange",
                            "Culinary": "green",
                            "Culture": "purple"
                        }
                        color = color_map.get(place.category, "gray")
                        
                        folium.Marker(
                            [place.latitude, place.longitude],
                            popup=f"{place.name}<br>{place.category}",
                            icon=folium.Icon(color=color, icon="info-sign")
                        ).add_to(m)
                    
                    st_folium(m, width=600, height=600)
                
                except ImportError:
                    st.warning("Install folium for map display: `pip install folium streamlit-folium`")
                    st.info(f"Current location: ({user_lat}, {user_lon})")
        
        # Display selected location details
        if st.session_state.selected_location:
            st.divider()
            st.subheader("📌 Selected Location")
            
            place = st.session_state.selected_location
            
            col_detail1, col_detail2, col_detail3, col_detail4 = st.columns(4)
            
            with col_detail1:
                st.metric("Name", place.name)
            with col_detail2:
                st.metric("Category", place.category)
            with col_detail3:
                st.metric("Distance", f"{place.distance_m:.0f}m")
            with col_detail4:
                st.metric("Rating", f"⭐ {place.rating if place.rating else 'N/A'}")
            
            st.markdown(f"**Address:** {place.address}")


# ==================== TAB 2: GENERATE TOUR ====================
with tab2:
    st.header("Generate Tour")
    
    if not st.session_state.selected_location:
        st.info("👈 First, select a location from the 'Discover Nearby Sites' tab")
    else:
        place = st.session_state.selected_location
        interests = st.session_state.get("current_interests", [])
        
        st.subheader(f"🎧 Tour for {place.name}")
        st.markdown(f"**Category:** {place.category} | **Address:** {place.address}")
        
        st.divider()
        
        # Tour settings
        col_settings1, col_settings2 = st.columns(2)
        
        with col_settings1:
            duration = st.slider(
                "Tour Duration (minutes)",
                min_value=5,
                max_value=60,
                value=15,
                step=5,
                help="How long should your tour be?"
            )
        
        with col_settings2:
            voice_style = st.selectbox(
                "Guide's Voice Style",
                options=["Friendly & Casual", "Professional & Detailed", "Enthusiastic & Energetic"],
                help="Choose your guide's personality"
            )
        
        st.divider()
        
        # Two-action workflow
        st.subheader("Tour Generation Process")
        
        col_action1, col_action2 = st.columns(2)
        
        # ---- ACTION 1: GENERATE TEXT ----
        with col_action1:
            st.markdown("**Step 1: Generate Tour Text**")
            st.markdown("Create the written tour content tailored to your location and interests.")
            
            if st.button("📝 Generate Text Content", type="primary", use_container_width=True):
                if "OPENAI_API_KEY" not in st.session_state:
                    st.error("Please enter your OpenAI API key in the sidebar.")
                else:
                    with st.spinner(f"🌍 Discovering {place.name}... Creating your personalized tour..."):
                        location_context = {
                            "location": place.name,
                            "address": place.address,
                            "latitude": place.latitude,
                            "longitude": place.longitude,
                            "category": place.category,
                            "interests": interests,
                            "timestamp": datetime.now().isoformat()
                        }
                        
                        try:
                            mgr = TourManager()
                            tour_text = run_async(
                                mgr.generate_text_tour,
                                place.name,
                                interests,
                                str(duration),
                                location_context
                            )
                            
                            st.session_state.tour_text = tour_text
                            st.success("✅ Tour text generated successfully!")
                            st.toast("Text ready for audio conversion", icon="✅")
                        
                        except Exception as e:
                            st.error(f"Error generating tour: {str(e)}")
        
        # ---- ACTION 2: GENERATE AUDIO ----
        with col_action2:
            st.markdown("**Step 2: Convert to Audio**")
            st.markdown("Convert the tour text to natural-sounding speech.")
            
            if st.session_state.tour_text:
                if st.button("🎙️ Generate Audio", type="primary", use_container_width=True):
                    with st.spinner("🎙️ Generating audio tour..."):
                        try:
                            progress_bar = st.progress(0)
                            tour_audio = tts(st.session_state.tour_text)
                            progress_bar.progress(100)
                            
                            st.success("✅ Audio generated successfully!")
                            st.toast("Audio ready to play", icon="🎧")
                        
                        except Exception as e:
                            st.error(f"Error generating audio: {str(e)}")
            else:
                st.button("🎙️ Generate Audio", type="secondary", use_container_width=True, disabled=True)
                st.caption("First, generate the text content in Step 1")
        
        st.divider()
        
        # Display tour content
        if st.session_state.tour_text:
            st.subheader("📝 Tour Content")
            
            with st.expander("View Full Tour Text", expanded=True):
                st.markdown(st.session_state.tour_text)
                
                # Word count and stats
                word_count = len(st.session_state.tour_text.split())
                estimated_duration = word_count / 150
                
                col_stats1, col_stats2, col_stats3 = st.columns(3)
                with col_stats1:
                    st.metric("Word Count", word_count)
                with col_stats2:
                    st.metric("Est. Duration", f"{estimated_duration:.1f} min")
                with col_stats3:
                    st.metric("Reading Speed", "150 wpm")
        
        # Display and download audio
        if "tour_audio" in st.session_state or (st.session_state.tour_text and os.path.exists("speech_tour.mp3")):
            st.subheader("🎧 Listen to Your Tour")
            
            if os.path.exists("speech_tour.mp3"):
                st.audio("speech_tour.mp3", format="audio/mp3")
                
                with open("speech_tour.mp3", "rb") as file:
                    st.download_button(
                        label="📥 Download Audio Tour",
                        data=file,
                        file_name=f"{place.name.lower().replace(' ', '_')}_tour.mp3",
                        mime="audio/mp3",
                        use_container_width=True
                    )
            
            # Tour summary
            st.divider()
            st.subheader("📊 Tour Summary")
            
            col_summary1, col_summary2, col_summary3, col_summary4 = st.columns(4)
            
            with col_summary1:
                st.metric("Location", place.name)
            with col_summary2:
                st.metric("Duration", f"{duration} min")
            with col_summary3:
                st.metric("Topics", len(interests))
            with col_summary4:
                st.metric("Category", place.category)

