# UI vocabulary taxonomy

Use the most specific term supported by the evidence. Start with the region's job, then identify the component and its visible parts. A chevron that opens another screen is a **Disclosure Indicator**. The entire tappable row can be a **List Item**. A single rectangle around both loses that distinction.

Use the canonical term for `name`. Use the category heading in lowercase kebab-case as the group ID in `category` and `categories[].id`: **Data Display** becomes `data-display`, **Game HUD** becomes `game-hud`. Aliases include platform names and common variants. Choose only those that fit the instance. The last column calls out misleading shorthand and near neighbors.

- [Layout](#layout) · [Navigation](#navigation) · [Mobile](#mobile) · [Desktop](#desktop)
- [Actions](#actions) · [Controls](#controls) · [Forms](#forms) · [Overlays](#overlays)
- [Feedback](#feedback) · [Data Display](#data-display) · [Typography](#typography) · [Icons](#icons)
- [Accessibility](#accessibility) · [Motion](#motion) · [Design Systems](#design-systems) · [Game HUD](#game-hud)

**Evidence matters.** A still image rarely establishes a hit area, focus order, sticky behavior, timing curve or token name. Use those terms when the source actually shows them, such as in a design specification, interaction sequence or annotated capture. Put proposed behavior in `suggestedProperties`. If a platform uses a more precise term outside this list, define it and give the closest applicable alias.

## Layout

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Screen | Layout | Complete interface view for one task or destination. | App screen, Page | A screenshot can include several windows or only part of a screen. |
| App Shell | Layout | Persistent structure framing the content that changes between destinations. | Application frame, Site shell | Excludes the destination's own controls. |
| Page Header | Layout | Introductory region containing the current page's title, context and actions. | Page masthead, Section header | Separate from global navigation. |
| Sticky Header | Layout | Header that scrolls with content until it reaches a boundary and then stays pinned. | Pinned header, Sticky section header | A fixed header stays in place from the start. |
| Hero Section | Layout | Prominent introductory region combining a primary message, media or action. | Hero, Feature panel | More than a large background image. |
| Hero Image | Layout | Dominant image that introduces the subject of a page, screen or feature. | Feature image, Cover image | Bound the artwork separately from overlaid controls. |
| Content Area | Layout | Region reserved for the current task's primary content. | Main pane, Content pane | Avoid “middle box.” |
| Sidebar | Layout | Side region for supporting content, tools or navigation alongside a main pane. | Side panel, Aside | A navigation rail has a narrower purpose. |
| Split View | Layout | Two or more adjacent panes showing related content at once. | Split pane layout, List-detail view | A decorative dividing line alone is insufficient. |
| Splitter | Layout | Movable boundary that reallocates space between adjacent panes. | Pane divider, Sash | A static divider has no resize behavior. |
| Card | Layout | Bounded grouping of content and optional actions about one entity or topic. | Content card, Tile | Rounded corners alone do not establish a card. |
| Card Header | Layout | Leading region identifying a card's subject and any local actions. | Card title area | The heading is a child of this region. |
| List | Layout | Ordered sequence of peer items presented along a common axis. | Item list, Collection list | Use a data table for aligned records with column headers. |
| List Item | Layout | Single peer entry within a list, including its associated controls. | List row, Cell | Distinguish the full row from its label. |
| Divider | Layout | Visible rule separating adjacent items or content groups. | Separator, Horizontal rule | A gap alone is spacing. |
| Grid | Layout | Two-dimensional arrangement of content aligned to shared rows and columns. | Layout grid, Tile grid | Shared geometry need not imply tabular data. |
| Gutter | Layout | Space separating adjacent columns or rows in a layout. | Grid gap, Column gap | Outer space is a margin. |
| Accordion | Layout | Stack of sections whose headers expand or collapse their associated content. | Expandable panels, Disclosure group | Distinguish section headers from the revealed panels. |

## Navigation

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Navigation Bar | Navigation | Horizontal region providing destination links or the current navigation context and traversal controls. | Navbar, Top app bar | Avoid an unqualified “bar.” |
| Back Button | Navigation | Control that returns to a previous view or history entry. | Back control, Navigate back | Navigating up a hierarchy can lead elsewhere. |
| Breadcrumb | Navigation | Ordered path from a hierarchy's root to the current location. | Breadcrumb trail, Path bar | The path may differ from the user's visit history. |
| Link | Navigation | Reference that navigates to another resource or a location within one. | Hyperlink, Anchor | Appearance alone cannot distinguish a link from a command. |
| Tab List | Navigation | Group of tabs controlling which associated content panel is displayed. | Tab strip, Tab bar | A set of mutually exclusive input values is a segmented control. |
| Tab | Navigation | Individual selector that activates a corresponding tab panel. | Tab item, Tab trigger | Use for the selector alone. |
| Tab Panel | Navigation | Content region associated with one tab in a tab list. | Tab pane, Tab content | Bound the displayed content separately from its selector. |
| Active Indicator | Navigation | Mark identifying the current destination by position, outline or fill. | Selection indicator, Tab underline | Selected and keyboard-focused items can differ. |
| Navigation Drawer | Navigation | Side surface that groups application destinations and can open or collapse. | Side drawer, Navigation menu | A persistent supporting pane may be a sidebar. |
| Navigation Rail | Navigation | Narrow vertical strip of top-level destinations, usually represented by icons with optional labels. | Side navigation rail, Icon rail | A tool palette exposes commands instead of destinations. |
| Bottom Navigation Bar | Navigation | Bottom-aligned set of controls that switches among main app destinations. | Bottom navigation, App tab bar | Exclude device-level navigation controls. |
| Pagination | Navigation | Controls that move between discrete pages of a collection. | Pager, Page navigation | A page number without controls is only a label. |
| Page Indicator | Navigation | Marks showing the current position within a finite sequence of pages or slides. | Page dots, Carousel indicator | Do not infer that the dots are tappable. |
| Step Indicator | Navigation | Ordered representation of the current stage and other stages in a multi-step task. | Progress tracker, Wizard steps | A numeric stepper changes a value. |
| Disclosure Indicator | Navigation | Accessory on an item signaling that further information or a destination is available. | Disclosure chevron, Detail indicator | The row may own the action. |
| Table of Contents | Navigation | Index of sections linking to positions within a document. | On-page navigation, Jump links | Each entry identifies a section in the current document. |

## Mobile

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Status Bar | Mobile | System strip reporting device state such as time, connectivity and battery level. | System status bar | Separate from the app's own header. |
| Safe Area Inset | Mobile | Edge distance reserved to keep essential content clear of system UI or display obstructions. | Safe inset, Safe area padding | Annotate a reserved strip only when its extent is known. |
| Home Indicator | Mobile | System gesture affordance near the lower edge for returning home or switching apps. | Gesture handle, Home bar | A sheet handle belongs to the sheet. |
| System Navigation Bar | Mobile | Device-level region for system navigation buttons or gesture affordances. | Android navigation bar, System button bar | App destinations belong to bottom navigation. |
| Display Cutout | Mobile | Interruption in the usable display shape accommodating sensors or a camera. | Notch, Camera cutout | A system activity surface can extend beyond the physical opening. |
| Software Keyboard | Mobile | On-screen key layout used to enter text or other values. | Virtual keyboard, On-screen keyboard | A numeric keypad is a specialized layout. |
| Input Accessory View | Mobile | App-provided controls displayed alongside the active keyboard for the focused input. | Keyboard toolbar, Input accessory bar | Distinguish from system word suggestions. |
| Pull-to-Refresh Indicator | Mobile | Feedback at a scroll boundary showing a pull gesture's threshold or refresh progress. | Refresh control, Refresh spinner | Verify its relationship to scrolling. |
| Swipe Action | Mobile | Item-specific command exposed or invoked by dragging a row laterally. | Row action, Swipe-to-delete | Bound the visible action. Avoid guessing the gesture path. |
| Contextual Action Bar | Mobile | Temporary header offering commands for an active selection or mode. | Selection toolbar, Contextual toolbar | Look for a selection count or mode exit control. |

## Desktop

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Window Title Bar | Desktop | Window frame region identifying the document or application and hosting window commands. | Title bar, Caption bar | Differentiate from a document heading. |
| Window Controls | Desktop | Group of controls for closing, minimizing and resizing a window. | Caption buttons, Traffic lights | Platform conventions vary. |
| Menu Bar | Desktop | Top-level set of named menus organizing commands for an application. | Application menu bar, Menubar | A toolbar presents individual actions directly. |
| Toolbar | Desktop | Row or strip of frequently used commands for a workspace or document. | Command bar, Tool strip | Avoid “icon bar” when the controls have a shared function. |
| Ribbon | Desktop | Tabbed command region grouping related tools into labeled sections. | Ribbon toolbar, Command ribbon | Ordinary document tabs switch content. |
| Tool Palette | Desktop | Collection of tools that set the active editing mode. | Toolbox, Tools panel | Distinguish tool selection from immediate commands. |
| Inspector Panel | Desktop | Pane showing details and editable properties for the current selection. | Property inspector, Properties pane | Name the subject in the description. |
| Tree View | Desktop | Hierarchical collection with branches that expand to reveal child items. | Outline view, Tree control | A flat indented list may lack expandable branches. |
| Tree Item | Desktop | Individual node within a tree, optionally owning a group of descendants. | Tree node, Outline row | The expand control is only part of this row. |
| Scrollbar | Desktop | Edge control representing the viewport's location within a larger scrollable area. | Scroll bar, Scroll indicator | A slider edits a value. |
| Scrollbar Thumb | Desktop | Movable scrollbar part whose position reflects the current scroll offset. | Scroll handle, Scroll box | Its length often reflects the visible fraction. |
| Resize Grip | Desktop | Handle at an object's boundary for changing its width or height. | Resize handle, Sizing grip | A drag handle may move the entire object. |
| Dock | Desktop | Persistent launcher strip with shortcuts to applications, files or running tasks. | Application dock, Launcher dock | Identify it as system UI when outside the app. |
| Taskbar | Desktop | Desktop region combining application switching, launch controls and system indicators. | Desktop panel, System taskbar | The notification area is one part of the taskbar. |

## Actions

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Primary Button | Actions | Button given highest visual priority for the main task in its context. | Primary action, Primary CTA | Check nearby alternatives before assigning priority. |
| Secondary Button | Actions | Lower-emphasis button offering an alternative to the primary action. | Secondary action, Secondary CTA | An outline is one possible treatment. |
| Text Button | Actions | Command rendered mainly as a text label with little or no surrounding surface. | Borderless button, Plain button | A text link leads to a destination. |
| Icon Button | Actions | Button whose visible action label is a pictogram. | Icon-only button, Symbol button | A decorative icon has no independent action. |
| Floating Action Button | Actions | Prominent action control elevated above the content surface, usually for a frequent creation task. | FAB, Extended FAB | A circular shape alone is insufficient. |
| Split Button | Actions | Paired control with a direct default command and a separate trigger for alternatives. | Split menu button, Dropdown split button | Identify the two activation regions separately. |
| Toggle Button | Actions | Button that retains a pressed or unpressed state after activation. | Latching button, Two-state button | A transient press animation is insufficient evidence. |
| Menu Button | Actions | Control that opens a menu of commands or destinations. | Menu trigger, Dropdown button | A select field stores a chosen value. |
| Close Button | Actions | Explicit command to dismiss the current surface, tab or window. | Dismiss button, Close control | A similar cross in a field may clear its value. |
| Disclosure Button | Actions | Control that expands or collapses associated content in place. | Expander, Disclosure toggle | A passive disclosure indicator can belong to a larger control. |

## Controls

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Segmented Control | Controls | Compact group of adjacent options for selecting a value or mode. | Segmented buttons, Segment group | Check whether the options instead control distinct tab panels. |
| Segment | Controls | One selectable option within a segmented control. | Segmented button, Segment item | Include the complete option surface. |
| Slider | Controls | Input that maps a movable control's position to a value within a bounded range. | Range input, Seek slider | Bound the composite control so the thumb fits at its current position. |
| Slider Track | Controls | Rail defining the slider's operative path and range. | Slider rail, Track | A thin rail can be smaller than the thumb. |
| Slider Thumb | Controls | Movable handle whose position specifies the current value or one end of a selected range. | Slider handle, Knob | Avoid “dot.” Use the visible handle's outline. |
| Slider Fill | Controls | Highlighted track segment encoding the selected interval or distance from a reference value. | Active track, Filled range | A progress indicator is generally read-only. |
| Tick Mark | Controls | Reference mark showing a discrete step or significant value along a scale. | Scale tick, Slider tick | Distinguish the mark from its textual label. |
| Value Label | Controls | Readout displaying the current value associated with a control. | Value indicator, Value bubble | Record visible units and precision. |
| Endpoint Label | Controls | Text identifying the meaning or value of one end of a range. | Range limit label, Min/max label | Distinguish a fixed limit from the current value. |
| Toggle Switch | Controls | Two-position input for turning a setting on or off. | Switch, On/off switch | The entire control includes a track and movable handle. |
| Checkbox | Controls | Input representing an independent choice, sometimes with a mixed state for grouped selections. | Check box, Tick box | A checkmark alone may indicate completion. |
| Radio Group | Controls | Set of labeled choices allowing at most one selected option. | Radio button group, Option group | Capture the group label and choices separately. |
| Radio Button | Controls | Single option within a mutually exclusive set of choices. | Option button, Radio input | A round indicator alone is ambiguous. |
| Stepper | Controls | Paired increment and decrement controls for changing a value by discrete amounts. | Numeric stepper, Quantity stepper | A step indicator reports task progress. |
| Filter Chip | Controls | Compact choice that applies, removes or represents a constraint on displayed results. | Filter pill, Filter token | A pill badge generally reports information. |
| Rating Control | Controls | Ordered set of marks allowing a user to assign a score. | Star rating input, Rating picker | A displayed score may be read-only. |
| Color Picker | Controls | Input for choosing a color from swatches, channels or a continuous color space. | Color chooser, Color well | A swatch can simply document a color. |
| Date Picker | Controls | Input for choosing a calendar date or interval. | Calendar picker, Date range picker | A schedule view may only display events. |
| Time Picker | Controls | Input for choosing a time of day from supported values. | Clock picker, Time selector | A duration input measures elapsed time. |

## Forms

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Form | Forms | Related inputs and actions for collecting or changing a set of values. | Data entry form, Edit form | Bound the whole task, including submission controls. |
| Fieldset | Forms | Group of related form controls sharing a semantic context. | Field group, Control group | A border does not establish a particular HTML element. |
| Legend | Forms | Label identifying a fieldset as a whole. | Group label, Fieldset title | A chart legend explains visual encodings. |
| Field Label | Forms | Text identifying the expected data or choice for an individual control. | Input label, Floating label | A placeholder can disappear during entry. |
| Text Field | Forms | Single-line control for entering or editing text. | Text input, Edit field | Use a more specific term when the field's function is clear. |
| Text Area | Forms | Input supporting multiple lines of text and embedded line breaks. | Multiline input, Textarea | A wrapped label is display text. |
| Password Field | Forms | Credential input that typically masks entered characters and may provide a reveal action. | Secure text field, Password input | Masking alone reveals nothing about storage. |
| Search Field | Forms | Text input used to locate content or narrow a result set. | Search box, Query field | The search icon is only one possible child. |
| Combobox | Forms | Input controlling a popup of candidate values, optionally permitting text entry. | Combo box, Autocomplete input | Do not assume every combobox is editable. |
| Select | Forms | Choice field for selecting one or more values from a prescribed list. | Select field, Dropdown list | A menu of commands serves a different purpose. |
| Placeholder Text | Forms | Hint displayed inside an empty input, usually replaced as the user enters data. | Input hint, Example value | Keep separate from a persistent label. |
| Helper Text | Forms | Supplementary guidance explaining an input's format, constraints or purpose. | Field hint, Assistive text | A validation message addresses the actual input state. |
| Error Message | Forms | Explanation of why a field or submission is invalid and how to correct it. | Validation error, Inline error | Color alone provides no recovery instruction. |
| Required Indicator | Forms | Mark or text specifying that a field must have a value before submission. | Required marker, Required asterisk | Verify the form's convention for symbols. |
| Character Counter | Forms | Readout of characters used or remaining against an input limit. | Length counter, Character count | Record whether the count increases or decreases if known. |
| Input Affix | Forms | Fixed prefix or suffix providing context such as a currency or unit inside a field. | Input prefix, Field suffix | A fixed unit is distinct from editable text. |
| Clear Button | Forms | Control that removes the current input value while retaining the field. | Clear affordance, Reset input button | Distinguish from closing the entire search surface. |
| File Drop Zone | Forms | Target region that accepts dragged files and may offer a file picker. | Upload area, Drop target | A plain upload button need not accept drops. |
| Token Input | Forms | Field representing multiple entered values as separately removable units. | Tag input, Chips input | A static set of labels has no entry affordance. |
| Verification Code Input | Forms | Field for entering a short confirmation code, sometimes drawn as individual character slots. | OTP input, Code field | Separated slots may share one editable input. |

## Overlays

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Dialog | Overlays | Secondary surface that presents a focused task or exchange within the current application. | Dialog window, Dialog box | Use when the image leaves background interaction uncertain. |
| Modal Dialog | Overlays | Foreground task surface that prevents interaction with the rest of the application until dismissed. | Modal window, Modal | Use evidence of modality before assuming input is blocked. |
| Alert Dialog | Overlays | Interruptive dialog requiring acknowledgment or a decision about an important condition. | Confirmation alert, Warning dialog | A passive status message needs no decision. |
| Tooltip | Overlays | Brief contextual description associated with a trigger, typically shown on hover or focus. | Tool tip, Hover hint | Interactive controls usually warrant a popover. |
| Popover | Overlays | Transient surface anchored to a trigger or location for related information or controls. | Anchored popup, Flyout panel | Describe the anchor and placement. |
| Context Menu | Overlays | Menu of commands specific to the selected item or invocation location. | Shortcut menu, Right-click menu | A general menu may be independent of selection. |
| Menu Item | Overlays | Individual command, choice or destination within a menu. | Menu entry, Menu option | The row may include a shortcut hint and icon. |
| Submenu | Overlays | Nested menu showing additional choices for a parent menu item. | Cascading menu, Flyout menu | If outside the item's bounds, name the trigger in the description and use a shared ancestor. |
| Bottom Sheet | Overlays | Surface attached to the lower edge that presents supplemental content or a task above the main view. | Modal bottom sheet, Persistent bottom sheet | Describe modality and detents only when supported. |
| Bottom Sheet Drag Handle | Overlays | Short grip near the sheet's top edge indicating that the sheet can be dragged. | Sheet grabber, Drag indicator | Distinguish from the system home indicator. |
| Side Sheet | Overlays | Edge-aligned surface exposing supplementary content or tools from the side of a view. | Slide-over panel, Side overlay | A navigation drawer primarily changes destinations. |
| Backdrop Scrim | Overlays | Layer that reduces the prominence of background content beneath a foreground surface. | Dimming layer, Modal backdrop | Its appearance alone cannot establish whether taps dismiss the surface. |
| Action Sheet | Overlays | Transient set of actions for a particular task or selection, typically including cancellation. | Action list, Options sheet | A sheet containing a full form is usually a bottom sheet. |
| Command Palette | Overlays | Searchable command surface that filters available operations and executes a selected result. | Command launcher, Quick actions menu | General search can return content without executing commands. |
| Coach Mark | Overlays | Contextual instructional callout pointing to a feature or action. | Teaching bubble, Product tour callout | Often part of guided onboarding. |
| Lightbox | Overlays | Focused media viewer presented over the source page or collection. | Image overlay, Gallery viewer | Identify navigation and dismissal controls separately. |

## Feedback

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Toast / Snackbar | Feedback | Brief, non-blocking status message confirming an operation or reporting a change. | Toast, Snackbar, Transient notification | Specify snackbar when an inline action such as Undo is available. |
| Alert Banner | Feedback | Prominent message spanning a region to communicate an issue or important update. | Notice banner, Message strip | Distinguish the message's scope from its visual width. |
| Skeleton Loader | Feedback | Temporary shapes approximating the arrangement of content while it loads. | Skeleton screen, Loading skeleton | Only mention shimmer if motion is demonstrated. |
| Spinner | Feedback | Cyclic activity indicator signaling ongoing work without a measurable completion fraction. | Busy indicator, Loading spinner | A determinate ring shows progress toward a value. |
| Progress Bar | Feedback | Linear indicator showing task completion or ongoing activity along a track. | Progress strip, Linear progress indicator | A slider lets the user manipulate a value. |
| Progress Ring | Feedback | Circular arc whose angular length represents a portion of a total. | Radial progress indicator, Completion ring | Distinguish from a rotating busy indicator. |
| Empty State | Feedback | Content shown when a collection or workspace has no items, often offering a next step. | Zero state, No-results state | Distinguish a first visit from a search with no matches. |
| Error State | Feedback | Replacement or fallback view explaining a failure and any available recovery steps. | Failure view, Error screen | A valid empty collection is a different condition. |
| Notification Dot | Feedback | Small mark on a destination or control signaling unseen activity. | Unread dot, Badge dot | A numeric count conveys more information. |
| Presence Indicator | Feedback | Mark reporting a person's current availability or connection state. | Online indicator, Availability badge | Interpret color using accompanying text or a known legend. |
| Undo Action | Feedback | Command offered after a reversible change to restore the prior state. | Undo button, Revert action | Undo operates after a change. Cancel usually abandons pending work. |

## Data Display

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Pill Badge | Data Display | Compact capsule-shaped label summarizing status, classification or a count. | Capsule badge, Status pill | A selectable filter chip has an input role. |
| Avatar | Data Display | Visual identity for a person or entity, usually an image or initials. | Profile image, Userpic | A circular image alone is insufficient. |
| Avatar Group | Data Display | Compact collection of avatars summarizing a set of participants or owners. | Avatar stack, Face pile | Identify overflow counts separately. |
| Tag | Data Display | Short metadata label assigning a category or descriptor to a record. | Metadata tag, Label chip | Describe any removal or filtering affordance separately. |
| Data Table | Data Display | Matrix of records and attributes organized by row and column headers. | Table view, Tabular view | For editable spreadsheet behavior, specify the interaction in the description. |
| Column Header | Data Display | Heading identifying the attribute shared by cells in a table column. | Column label, Header cell | A sort control may be nested within the header. |
| Row Header | Data Display | Header cell identifying the record or group described across a row. | Row label, Stub heading | The first cell is not necessarily a header. |
| Sort Indicator | Data Display | Mark conveying whether a column is sorted and in which direction. | Sort arrow, Ordering indicator | An arrow without ordering context may indicate disclosure. |
| Summary Row | Data Display | Row containing calculated aggregates for a table or group of records. | Totals row, Subtotal row | Some tables repeat group summaries. |
| KPI Card | Data Display | Compact panel emphasizing one key metric and optional period, comparison or trend. | Metric card, KPI tile | Specify the value, unit and time window shown. |
| Sparkline | Data Display | Small inline chart encoding a trend with minimal labeling and axes. | In-cell chart, Microchart | Avoid “squiggle.” |
| Line Chart | Data Display | Plot connecting ordered observations to show change across a continuous or ordered dimension. | Line graph, Time-series plot | Describe the encoded series and horizontal scale. |
| Bar Chart | Data Display | Chart comparing values through bar lengths measured from a common baseline. | Bar graph, Column chart | A histogram groups observations into numerical bins. |
| Donut Chart | Data Display | Circular plot using ring segments to show parts of a whole. | Doughnut chart, Ring chart | A progress ring usually represents one completion fraction. |
| Heatmap | Data Display | Visualization mapping data magnitude to color across a matrix or spatial region. | Heat map, Intensity map | Capture the color scale when shown. |
| Chart Legend | Data Display | Key matching visual encodings such as color or line style to categories or values. | Plot key, Series legend | An axis label describes a dimension. |
| Axis Title | Data Display | Text identifying a chart dimension and often its unit. | Axis label, Scale title | Individual tick labels identify positions on the scale. |
| Data Label | Data Display | Text attached to a plotted mark to show its name or value. | Point label, Direct label | A tooltip appears conditionally. |
| Timeline | Data Display | Chronological arrangement of events along a shared sequence or time axis. | Event stream, Activity timeline | A task step indicator can be independent of time. |
| Calendar Grid | Data Display | Date-aligned arrangement of days, time slots or scheduled events. | Calendar view, Month grid | Verify selection behavior before calling it a date picker. |
| Kanban Board | Data Display | Work items grouped into columns representing workflow stages. | Task board, Workflow board | A general multi-column layout need not represent workflow. |
| Description List | Data Display | Group of terms paired with corresponding descriptions or property values. | Definition list, Key-value list | Record relationships between labels and values. |

## Typography

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Heading | Typography | Text naming a page, section or content group and establishing its place in the hierarchy. | Title, Section heading | Font size alone does not establish semantic heading level. |
| Eyebrow | Typography | Short contextual label placed above a heading, often indicating a category or series. | Overline, Kicker | Differentiate from a subtitle below the title. |
| Supporting Text | Typography | Secondary text adding detail to a heading, option or item. | Secondary text, Subheading | Use helper text for field-specific guidance. |
| Body Text | Typography | Main reading content presented in sentences or paragraphs. | Body copy, Paragraph text | Identify interactive spans separately. |
| Caption | Typography | Short explanation associated with a figure, image or table. | Figure caption, Image caption | Closed captions transcribe audio. |
| Block Quote | Typography | Visually separated passage attributed to another speaker or source. | Block quotation, Quotation block | A pull quote may repeat the page's own text. |
| Code Block | Typography | Dedicated region preserving the line structure and spacing of source code or commands. | Code snippet, Preformatted block | An inline code span remains in paragraph flow. |
| Keyboard Shortcut Hint | Typography | Visible key combination associated with a specific command. | Accelerator label, Key hint | A hint does not prove that the shortcut is enabled. |
| Truncation Ellipsis | Typography | Ellipsis showing that text has been shortened to fit its available space. | Text ellipsis, Omission mark | An overflow icon triggers more actions. |

## Icons

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Leading Icon | Icons | Symbol preceding a label or value in the interface's reading direction. | Start icon, Prefix icon | Describe its meaning separately from its position. |
| Trailing Icon | Icons | Symbol following a label or value in the interface's reading direction. | End icon, Suffix icon | Use a more specific term when its job is known. |
| App Icon | Icons | Graphic identifying an application on a launcher, dock or system surface. | Launcher icon, Application icon | A product's wordmark may use different artwork. |
| Favicon | Icons | Small site identifier displayed by browser UI such as tabs and bookmarks. | Site icon, Browser tab icon | Attribute it to the correct tab. |
| Chevron | Icons | Angled two-stroke glyph suggesting direction or expansion. | Angle icon, Chevron glyph | Use Disclosure Indicator when the navigational role is clear. |
| Overflow Icon | Icons | Glyph indicating additional commands, often three horizontal or vertical dots. | More icon, Kebab icon, Meatballs icon | The enclosing control is typically a menu button. |
| Hamburger Icon | Icons | Stack of short horizontal strokes commonly used to represent a navigation menu. | Menu icon, Three-line icon | Distinguish the glyph from the menu it reveals. |
| Drag Handle | Icons | Visible grip marking the part of an item used to move or reorder it. | Reorder grip, Drag affordance | Prefer Bottom Sheet Drag Handle for the sheet-specific grip. |

## Accessibility

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Touch Target / Hit Area | Accessibility | Region in which a pointer or touch activates a specific control. | Touch target, Hit area, Tap target | Use measured or documented bounds. A visible glyph can be much smaller. |
| Focus Ring | Accessibility | Visible outline around the element that currently receives keyboard input. | Focus outline, Focus indicator | Selection and validation borders can look similar. |
| Skip Link | Accessibility | Navigation shortcut bypassing a repeated block and moving directly to a target region. | Skip navigation link, Skip-to-content link | Some appear only on keyboard focus. |
| Closed Captions | Accessibility | Synchronized text conveying speech and relevant sounds that viewers can enable or disable. | CC, Closed captioning | Translation subtitles may omit non-speech audio. |
| Transcript | Accessibility | Text alternative representing spoken content and relevant audio in reading order. | Audio transcript, Media transcript | A transcript can be read independently of playback. |
| Text Caret | Accessibility | Visible insertion point for the next character in editable text. | Insertion cursor, Text cursor | Distinguish it from the pointer's I-beam shape. |
| Focus Order | Accessibility | Sequence in which controls receive sequential keyboard focus. | Tab order, Keyboard traversal order | Annotate an explicit traversal diagram or a tested sequence. |
| Accessible Name | Accessibility | Programmatic label identifying an object to assistive technology. | Accessibility label, Computed name | Use an accessibility inspector or supplied annotation to verify it. |
| Landmark | Accessibility | Programmatically identified major region that assistive technology can navigate to directly. | Landmark region, Navigation landmark | Visual grouping alone cannot establish the exposed role. |
| Reduced Motion Setting | Accessibility | Preference allowing users to limit nonessential animation and movement. | Reduce motion, Motion reduction control | A still capture cannot establish the effect of the setting. |

## Motion

These terms are useful for motion studies, editor timelines, storyboards and verified interaction sequences. For a single frame, prefer naming the visible component.

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Enter Transition | Motion | Change that introduces an element into a visible state. | Entrance animation, Appear transition | Name the animated properties when known. |
| Exit Transition | Motion | Change that removes an element from view. | Leave transition, Dismissal animation | An exit can use different timing from an entrance. |
| Shared Element Transition | Motion | Transition preserving an object's apparent identity as its geometry changes between views. | Matched geometry transition, Hero transition | Verify continuity between the two views. |
| Crossfade | Motion | Overlapping opacity changes that replace one visible element with another. | Dissolve, Cross-dissolve | A single fade does not establish a crossfade. |
| Parallax Scrolling | Motion | Scroll-linked movement of visual layers at different rates to suggest depth. | Scroll parallax, Parallax effect | Overlapping static layers are insufficient evidence. |
| Spring Animation | Motion | Motion driven by a restoring force and damping toward a target value. | Damped spring, Spring response | Overshoot alone cannot identify the implementation. |
| Easing Curve | Motion | Function mapping normalized time to animation progress. | Timing function, Interpolation curve | Duration is a separate parameter. |
| Keyframe | Motion | Defined value of an animated property at a specific position on a timeline. | Key frame, Animation key | Intermediate frames may be interpolated. |

## Design Systems

Use these names for the corresponding specimens, annotations or controls in design tools and documentation. An observed color can match several semantic tokens.

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Design Token | Design Systems | Named design decision mapped to a reusable value or a reference to another token. | Style token, Semantic token | Preserve the source's identifier when visible. |
| Component Variant | Design Systems | Defined configuration of a component family, such as its size or emphasis. | Component variation, Style variant | A transient interaction state can occur across several variants. |
| Component State | Design Systems | Presentation associated with a condition such as focus, loading or invalid input. | UI state, Interaction state | Use `state` on the component unless annotating a state specimen. |
| Color Swatch | Design Systems | Sample surface representing a color in a palette or picker. | Color chip, Color sample | A swatch may display both a value and a token name. |
| Type Scale | Design Systems | Ordered set of text sizes used to establish typographic hierarchy. | Typography scale, Font size scale | Record units only when provided. |
| Spacing Scale | Design Systems | Set of named or numbered intervals for gaps, margins and padding. | Space scale, Spacing ramp | One measured gap cannot establish the scale. |
| Anatomy Diagram | Design Systems | Annotated view identifying a component's constituent parts and their relationships. | Component anatomy, Parts diagram | Distinguish diagram callouts from runtime UI. |
| Responsive Breakpoint | Design Systems | Threshold at which a layout changes arrangement or behavior in response to available space. | Layout breakpoint, Width breakpoint | The screenshot width alone does not establish a threshold. |

## Game HUD

| Canonical Term | Category | Definition | Aliases | Distinction |
| --- | --- | --- | --- | --- |
| Heads-Up Display | Game HUD | In-play interface presenting status, objectives and controls alongside the game world. | HUD, In-game overlay | Exclude unrelated launcher and pause menus. |
| Health Meter | Game HUD | Indicator of the remaining damage a character or object can sustain. | Health bar, HP gauge, Life hearts | Establish meaning from labels or context before relying on color. |
| Shield Meter | Game HUD | Gauge representing a protective resource that absorbs or mitigates incoming damage. | Shield bar, Barrier gauge | Distinguish from health when both are displayed. |
| Stamina Meter | Game HUD | Gauge of available effort for actions such as sprinting, climbing or dodging. | Stamina bar, Endurance gauge | A generic energy gauge may power other abilities. |
| Experience Meter | Game HUD | Progress indicator showing accumulated experience toward a level threshold. | XP bar, Level progress gauge | The level number is a separate readout. |
| Reticle | Game HUD | Targeting mark indicating the current aim point or spread. | Crosshair, Aim point | A hit marker confirms an outcome. |
| Hit Marker | Game HUD | Visual cue near the aim point confirming that an attack connected. | Hit confirmation, Hit indicator | A permanent targeting reticle has a different role. |
| Damage Direction Indicator | Game HUD | Directional cue showing the source of incoming damage relative to the player or camera. | Damage arc, Directional hit indicator | A proximity warning may precede damage. |
| Compass Strip | Game HUD | Horizontal heading scale showing orientation and optionally bearings to objectives. | Compass ribbon, Heading tape | A minimap represents spatial positions in two dimensions. |
| Minimap | Game HUD | Reduced map of nearby terrain, entities and points of interest visible during play. | Mini-map, Radar map | A full map screen has a broader scope. |
| Waypoint Marker | Game HUD | Symbol indicating the location or direction of a selected destination. | Navigation beacon, Objective marker | A distance label may accompany the symbol. |
| Objective Tracker | Game HUD | Persistent list of current goals and their completion conditions or counts. | Quest tracker, Mission tracker | Distinguish from a complete quest journal. |
| Ammo Counter | Game HUD | Numeric readout of ammunition available to the active weapon. | Ammunition display, Magazine counter | Identify loaded and reserve counts separately when labeled. |
| Hotbar | Game HUD | Strip of slots providing rapid access to assigned items or abilities. | Quickbar, Action bar | An inventory grid may include unassigned items. |
| Cooldown Indicator | Game HUD | Countdown or fill showing when an ability or item can be used again. | Cooldown timer, Recharge sweep | Distinguish timed unavailability from a missing resource. |
| Scoreboard | Game HUD | Comparative display of participants, scores and other match statistics. | Match standings, Score table | An individual score counter has no comparison rows. |
| Kill Feed | Game HUD | Recent event list showing eliminations and the participants involved. | Elimination feed, Frag log | A general chat log can contain unrelated messages. |
| Interaction Prompt | Game HUD | Contextual instruction identifying an available action and its input binding. | Action prompt, Button prompt | Record the displayed key or controller glyph. |
| Floating Combat Text | Game HUD | In-world text reporting combat outcomes near the affected entity. | Damage numbers, Combat numbers | Distinguish from a fixed combat log. |
