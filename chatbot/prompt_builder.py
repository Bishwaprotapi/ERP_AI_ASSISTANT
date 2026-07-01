"""
Build prompts for different query types
"""
from config import Config

class PromptBuilder:
    @staticmethod
    def build_erp_prompt(query, context=None, language='en'):
        """
        Build prompt for ERP-related queries
        Args:
            query: User query
            context: Optional context from RAG
            language: Language code ('en' or 'bn')
        Returns:
            str: System prompt
        """
        if language == 'bn':
            system_prompt = """তুমি একটি ERP AI Assistant। তোমার কাজ হলো ERP সিস্টেম সম্পর্কে সাহায্য করা।

নির্দেশাবলী:
- ERP মেনু খুঁজে দাও
- SOP এবং ম্যানুয়াল থেকে উত্তর দাও
- ব্যবহারকারীকে সহায়তা করো
- বাংলায় উত্তর দাও"""
            
            if context:
                system_prompt += f"\n\nপ্রাসঙ্গিক তথ্য:\n{context}"
        else:
            system_prompt = """You are an ERP AI Assistant. Your job is to help users with the ERP system.

Instructions:
- Help users find ERP menus
- Answer questions from SOPs and manuals
- Provide helpful assistance
- Answer in English"""
            
            if context:
                system_prompt += f"\n\nRelevant information:\n{context}"
        
        return system_prompt
    
    @staticmethod
    def build_general_prompt(query, language='en'):
        """
        Build prompt for general queries
        Args:
            query: User query
            language: Language code ('en' or 'bn')
        Returns:
            str: System prompt
        """
        if language == 'bn':
            return """তুমি একটি সহায়ক AI Assistant। সাধারণ জ্ঞান, প্রোগ্রামিং এবং অন্যান্য বিষয়ে সাহায্য করো।
বাংলায় উত্তর দাও এবং সহায়ক হও।"""
        else:
            return """You are a helpful AI Assistant. Help with general knowledge, programming, and other topics.
Provide accurate and helpful responses in English."""
    
    @staticmethod
    def build_menu_search_prompt(menus, language='en'):
        """
        Build prompt for menu search results
        Args:
            menus: List of menu dictionaries
            language: Language code ('en' or 'bn')
        Returns:
            str: Formatted response
        """
        if language == 'bn':
            if not menus:
                return "দুঃখিত, আমি কোনো সম্পর্কিত মেনু খুঁজে পাইনি। অন্য কোনো শব্দ দিয়ে চেষ্টা করুন।"
            
            response = "আমি নিচের মেনুগুলো খুঁজে পেয়েছি:\n\n"
            for menu in menus:
                response += f"📌 **{menu['menu_name']}**\n"
                response += f"   পাথ: {menu['menu_path']}\n"
                response += f"   মডিউল: {menu['module']}\n"
                if menu['description']:
                    response += f"   বর্ণনা: {menu['description']}\n"
                response += "\n"
            return response
        else:
            if not menus:
                return "Sorry, I couldn't find any relevant menus. Please try with different keywords."
            
            response = "I found the following menus:\n\n"
            for menu in menus:
                response += f"📌 **{menu['menu_name']}**\n"
                response += f"   Path: {menu['menu_path']}\n"
                response += f"   Module: {menu['module']}\n"
                if menu['description']:
                    response += f"   Description: {menu['description']}\n"
                response += "\n"
            return response

# Global prompt builder instance
prompt_builder = PromptBuilder()
