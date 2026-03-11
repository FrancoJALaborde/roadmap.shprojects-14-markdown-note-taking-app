import markdown
import language_tool_python
from typing import List, Dict, Any

class MarkdownService:
    """
    Service for rendering Markdown to HTML.
    """
    @staticmethod
    def render_to_html(content: str) -> str:
        """
        Renders markdown content to HTML.
        
        Args:
            content: Markdown string.
            
        Returns:
            HTML string.
        """
        return markdown.markdown(content, extensions=['extra', 'codehilite', 'toc'])

class GrammarService:
    """
    Service for checking grammar and spelling in text.
    """
    def __init__(self):
        try:
            # We use 'en-US' by default. This might take a moment to download on first run.
            self.tool = language_tool_python.LanguageTool('en-US')
            self.available = True
        except Exception as e:
            # Usually fails if Java is not installed
            print(f"GrammarService warning: {e}")
            self.tool = None
            self.available = False

    def check_grammar(self, text: str) -> List[Dict[str, Any]]:
        """
        Checks the grammar of the given text.
        
        Args:
            text: The text to check.
            
        Returns:
            A list of matches with suggestions and error descriptions.
        """
        if not self.available or self.tool is None:
            # Return empty matches or handle as error if preferred
            # For this app, we return an empty list but could log the issue
            return []

        matches = self.tool.check(text)
        results = []
        for match in matches:
            results.append({
                "message": match.message,
                "short_message": match.shortMessage,
                "replacements": match.replacements,
                "offset": match.offset,
                "length": match.errorLength,
                "context": match.context,
                "rule_id": match.ruleId,
                "category": match.category,
                "rule_issue_type": match.ruleIssueType
            })
        return results
