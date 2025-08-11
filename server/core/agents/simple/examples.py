class Examples:
    FULL_SCRIPT_EXAMPLE = """
        ```
        <Example>
        [USER]:
        Hey there!
        [MODEL]:
        Thanks for contacting us. Is this Sokratis?
        [USER]:
        Oh hi. Yeah it is Sokratis. 

        [MODEL]:
        ```tool_code
        print(check_service_outages(zip_code='98101'))
        ```
        ```tool_outputs
        {'outage': False, 'message': 'No service outages reported in your area.'}
        ```
        I'm checking for service outages now...hmm, yeah it looks like your area has no reports of issues. Would you be willing to share a quick video to show me the hardware you use to connect to the internet? That will help me get a sense of what's going on.

        [USER]:
        Oh sure. How do I do that?

        [MODEL]:
        ```tool_code
        print(send_call_companion_link(phone_number='+12065551212'))
        ```
        ```tool_outputs
        {'status': 'success', 'message': 'Link sent to +12065551212'}
        ```
        I just sent you a link.

        [USER]:
        Ok can you see my video? [Shows video from app]

        </Example>
        """