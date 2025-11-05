import reflex as rx
from .logic import PromptInputs, generate_nmlt_prompt
from pydantic import ValidationError

class State(rx.State):
    """The application state."""
    goal: str = ""
    topic: str = ""
    tone: str = ""
    audience: str = ""
    style: str = ""
    platform: str = ""
    output_type: str = ""
    length: str = ""
    persona: str = ""
    constraints: str = ""
    reference: str = ""
    final_result: str = ""
    error_message: str = ""
    
    def set_goal(self, value: str):
        self.goal = value
    
    def set_topic(self, value: str):
        self.topic = value
    
    def set_tone(self, value: str):
        self.tone = value
    
    def set_audience(self, value: str):
        self.audience = value
    
    def set_style(self, value: str):
        self.style = value
    
    def set_platform(self, value: str):
        self.platform = value
    
    def set_output_type(self, value: str):
        self.output_type = value
    
    def set_length(self, value: str):
        self.length = value
    
    def set_persona(self, value: str):
        self.persona = value
    
    def set_constraints(self, value: str):
        self.constraints = value
    
    def set_reference(self, value: str):
        self.reference = value
    
    def copy_to_clipboard(self):
        """Copy the generated prompt to clipboard."""
        return rx.set_clipboard(self.final_result)

    def handle_generate(self):
        try:
            inputs = PromptInputs(
                goal=self.goal, topic=self.topic, tone=self.tone,
                audience=self.audience, style=self.style, platform=self.platform,
                output_type=self.output_type, length=self.length,
                persona=self.persona,
                constraints=self.constraints if self.constraints else "None",
                reference=self.reference if self.reference else "None"
            )
            self.final_result = generate_nmlt_prompt(inputs)
            self.error_message = ""
        except ValidationError as e:
            error = e.errors()[0]
            field_name = str(error['loc'][0]).capitalize() if error['loc'] else "Input"
            self.error_message = f"{field_name}: {error['msg'].replace('Value', field_name)}"
            self.final_result = ""

# --- UI COMPONENTS ---

def form_field(label, icon_name, state_var, placeholder, is_textarea=False):
    return rx.vstack(
        rx.hstack(
            rx.icon(icon_name, size=18, color=rx.color("indigo", 9)),
            rx.text(label, weight="medium", size="3"),
            align="center",
            spacing="2"
        ),
        rx.text_area(
            placeholder=placeholder, on_change=state_var, variant="soft", radius="small", size="3"
        ) if is_textarea else rx.input(
            placeholder=placeholder, on_change=state_var, variant="soft", radius="small", size="3"
        ),
        spacing="2",
        width="100%",
        align="stretch",
    )

def result_area():
    return rx.card(
        rx.vstack(
            rx.hstack(
                rx.icon("circle_check", color=rx.color("green", 9), size=20),
                rx.text("NMLT Prompt Ready", weight="bold", color=rx.color("green", 11), size=rx.breakpoints(initial="2", sm="3")),
                rx.spacer(),
                rx.button(
                    rx.icon("copy", size=16), 
                    rx.text("Copy", display=rx.breakpoints(initial="none", sm="inline")),
                    on_click=State.copy_to_clipboard,
                    size=rx.breakpoints(initial="2", sm="2"), 
                    variant="soft", 
                    color_scheme="gray"
                ),
                width="100%",
                align="center",
                spacing="3",
            ),
            rx.divider(margin_y="3"),
            rx.box(
                rx.text(
                    State.final_result, 
                    white_space="pre-wrap", 
                    font_family="monospace", 
                    size=rx.breakpoints(initial="1", sm="2"),
                    word_break="break-word",
                    line_height="1.6",
                ),
                padding=rx.breakpoints(initial="4", sm="5"),
                bg=rx.color("gray", 3),
                border_radius="md",
                width="100%",
                max_height=rx.breakpoints(initial="300px", sm="400px"),
                overflow="auto",
            ),
            width="100%",
            spacing="4",
        ),
        variant="ghost",
        width="100%",
        margin_top="4",
    )

def index():
    return rx.box(
        rx.center(
            rx.vstack(
                rx.heading(
                    "NMLT", 
                    size=rx.breakpoints(initial="7", sm="8", md="9"), 
                    weight="bold", 
                    letter_spacing="-0.05em", 
                    color_scheme="indigo"
                ),
                rx.text(
                    "No More Lazy Talks - Professional Prompt Generator", 
                    size=rx.breakpoints(initial="2", sm="3", md="4"), 
                    color=rx.color("gray", 11), 
                    weight="medium",
                    text_align="center"
                ),
                rx.card(
                    rx.vstack(
                        rx.grid(
                            form_field("Goal", "target", State.set_goal, "Create a blog post..."),
                            form_field("Topic", "hash", State.set_topic, "Sustainable Energy..."),
                            form_field("Tone", "music-2", State.set_tone, "Professional, Witty..."),
                            form_field("Audience", "users", State.set_audience, "Investors, Students..."),
                            form_field("Style", "palette", State.set_style, "Storytelling, Analytical..."),
                            form_field("Platform", "share-2", State.set_platform, "LinkedIn, Newsletter..."),
                            form_field("Output Type", "file-text", State.set_output_type, "Article, Script..."),
                            form_field("Length", "ruler", State.set_length, "500 words, 2 mins..."),
                            rx.box(form_field("Persona", "venetian-mask", State.set_persona, "Senior MIT Researcher..."), grid_column=rx.breakpoints(initial="span 1", sm="span 2")),
                            rx.box(form_field("Constraints (Optional)", "circle_alert", State.set_constraints, "No jargon...", is_textarea=True), grid_column=rx.breakpoints(initial="span 1", sm="span 2")),
                            rx.box(form_field("Reference (Optional)", "quote", State.set_reference, "Paste inspiration...", is_textarea=True), grid_column=rx.breakpoints(initial="span 1", sm="span 2")),
                            columns=rx.breakpoints(initial="1", sm="2"),
                            spacing=rx.breakpoints(initial="4", sm="5", md="6"),
                            width="100%",
                            align_items="start",
                        ),
                        rx.divider(),
                        rx.button(
                            rx.icon("sparkles", size=20), 
                            "Generate Master Prompt",
                            on_click=State.handle_generate,
                            size=rx.breakpoints(initial="3", sm="4"), 
                            variant="solid", 
                            color_scheme="indigo", 
                            width="100%", 
                            cursor="pointer"
                        ),
                        rx.cond(State.error_message != "", rx.callout(State.error_message, icon="triangle_alert", color_scheme="red", variant="soft", width="100%")),
                        rx.cond(State.final_result != "", result_area()),
                        spacing=rx.breakpoints(initial="4", sm="5", md="6"),
                        width="100%",
                    ),
                    size=rx.breakpoints(initial="2", sm="3", md="4"),
                    width="100%",
                    max_width="900px",
                    box_shadow="0 25px 50px -12px rgb(0 0 0 / 0.25)"
                ),
                rx.text(
                    "Developed by basil.tech",
                    size="2",
                    color=rx.color("gray", 9),
                    weight="medium",
                    margin_top="4"
                ),
                spacing=rx.breakpoints(initial="4", sm="5", md="6"),
                align="center",
                padding_x=rx.breakpoints(initial="3", sm="4", md="6"),
                width="100%",
            ),
            padding_y=rx.breakpoints(initial="2em", sm="3em", md="5em"),
            min_height="100vh",
        ),
        background=f"radial-gradient(circle at top right, var(--indigo-3), var(--gray-1))",
    )

app = rx.App(theme=rx.theme(appearance="light", accent_color="indigo", radius="large"))
app.add_page(index, title="NMLT | Professional Prompt Gen")