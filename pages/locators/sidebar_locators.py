from dataclasses import dataclass

@dataclass
class SidebarLocators():
    # Section Headers
    ELEMENTS_SECTION_HEADER = ("xpath", "//div[contains(@class,accordion)]//div[contains(text(), 'Elements')]", "Elements Section Header")
    FORMS_SECTION_HEADER = ("xpath", "//div[contains(@class,accordion)]//div[contains(text(), 'Forms')]", "Forms Section Header")
    ALERTS_SECTION_HEADER = ("xpath", "//div[contains(@class,accordion)]//div[contains(text(), 'Alerts, Frame & Windows')]", "Alerts Section Header")
    WIDGETS_SECTION_HEADER = ("xpath", "//div[contains(@class,accordion)]//div[contains(text(), 'Widgets')]", "Widgets Section Header")
    INTERACTIONS_SECTION_HEADER = ("xpath", "//div[contains(@class,accordion)]//div[contains(text(), 'Interactions')]", "Interactions Section Header")
    BOOK_STORE_SECTION_HEADER = ("xpath", "//div[contains(@class,accordion)]//div[contains(text(), 'Book Store Application')]", "Book Store Section Header")
    # Elements Section
    TEXT_BOX_MENU = ("xpath", "//span[contains(text(), 'Text Box')]", "Elements Card")
    TEXT_BOX_MENU = ("xpath", "//span[contains(text(), 'Text Box')]", "Text Box Menu")
    CHECK_BOX_MENU = ("xpath", "//span[contains(text(), 'Check Box')]", "Check Box Menu")
    RADIO_BUTTON_MENU = ("xpath", "//span[contains(text(), 'Radio Button')]", "Radio Button Menu")
    WEB_TABLES_MENU = ("xpath", "//span[contains(text(), 'Web Tables')]", "Web Tables Menu")
    BUTTONS_MENU = ("xpath", "//span[contains(text(), 'Buttons')]", "Buttons Menu")
    LINKS_MENU = ("xpath", "//span[contains(text(), 'Links')]", "Links Menu")
    BROKEN_LINKS_MENU = ("xpath", "//span[contains(text(), 'Broken Links')]", "Broken Links Menu")
    UPLOAD_DOWNLOAD_MENU = ("xpath", "//span[contains(text(), 'Upload and Download')]", "Upload Download Menu")
    DYNAMIC_PROPERTIES_MENU = ("xpath", "//span[contains(text(), 'Dynamic Properties')]", "Dynamic Properties Menu")
    # Forms Section
    PRACTICE_FORM_MENU = ("xpath", "//span[contains(text(), 'Practice Form')]", "Practice Form Menu")
    # Alerts, Frame & Windows Section
    BROWSER_WINDOWS_MENU = ("xpath", "//span[contains(text(), 'Browser Windows')]", "Browser Windows Menu")
    ALERTS_MENU = ("xpath", "//span[contains(text(), 'Alerts')]", "Alerts Menu")
    FRAMES_MENU = ("xpath", "//span[contains(text(), 'Frames')]", "Frames Menu")
    NESTED_FRAMES_MENU = ("xpath", "//span[contains(text(), 'Nested Frames')]", "Nested Frames Menu")
    MODAL_DIALOGS_MENU = ("xpath", "//span[contains(text(), 'Modal Dialogs')]", "Modal Dialogs Menu")
    # Widgets Section
    ACCORDIAN_MENU = ("xpath", "//span[contains(text(), 'Accordian')]", "Accordian Menu")
    AUTO_COMPLETE_MENU = ("xpath", "//span[contains(text(), 'Auto Complete')]", "Auto Complete Menu")
    DATE_PICKER_MENU = ("xpath", "//span[contains(text(), 'Date Picker')]", "Date Picker Menu")
    SLIDER_MENU = ("xpath", "//span[contains(text(), 'Slider')]", "Slider Menu")
    PROGRESS_BAR_MENU = ("xpath", "//span[contains(text(), 'Progress Bar')]", "Progress Bar Menu")
    TABS_MENU = ("xpath", "//span[contains(text(), 'Tabs')]", "Tabs Menu")
    TOOL_TIPS_MENU = ("xpath", "//span[contains(text(), 'Tool Tips')]", "Tool Tips Menu")
    MENU_MENU = ("xpath", "//span[contains(text(), 'Menu')]", "Menu Menu")
    SELECT_MENU_MENU = ("xpath", "//span[contains(text(), 'Select Menu')]", "Select Menu Menu")
    # Interactions Section
    SORTABLE_MENU = ("xpath", "//span[contains(text(), 'Sortable')]", "Sortable Menu")
    SELECTABLE_MENU = ("xpath", "//span[contains(text(), 'Selectable')]", "Selectable Menu")
    RESIZABLE_MENU = ("xpath", "//span[contains(text(), 'Resizable')]", "Resizable Menu")
    DROPPABLE_MENU = ("xpath", "//span[contains(text(), 'Droppable')]", "Droppable Menu")
    DRAGGABLE_MENU = ("xpath", "//span[contains(text(), 'Dragabble')]", "Draggable Menu")
    # Book Store Application Section
    LOGIN_MENU = ("xpath", "//span[contains(text(), 'Login')]", "Login Menu")
    BOOK_STORE_MENU = ("xpath", "//span[contains(text(), 'Book Store')]", "Book Store Menu")
    PROFILE_MENU = ("xpath", "//span[contains(text(), 'Profile')]", "Profile Menu")
    BOOK_STORE_API_MENU = ("xpath", "//span[contains(text(), 'Book Store API')]", "Book Store API Menu")
    