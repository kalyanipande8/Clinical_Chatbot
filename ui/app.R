library(shiny)
library(httr)
library(jsonlite)

# Define UI
ui <- fluidPage(
  titlePanel("Clinical Data Chatbot"),
  
  sidebarLayout(
    sidebarPanel(
      textInput("query", "Enter your query:", placeholder = "e.g., side effects of Drug X"),
      numericInput("top_k", "Number of results:", value = 3, min = 1, max = 10),
      selectInput("category", "Filter by Category (Mock):", 
                  choices = c("All", "Safety", "Efficacy", "Demographics")),
      actionButton("search_btn", "Search", class = "btn-primary")
    ),
    
    mainPanel(
      tabsetPanel(
        tabPanel("Search Results", 
                 br(),
                 uiOutput("results_ui")
        ),
        tabPanel("Data View", 
                 p("This tab could display the raw data table."),
                 tableOutput("data_table")
        ),
        tabPanel("About",
                 h4("Clinical Data Chatbot"),
                 p("This tool uses embedding models to search through clinical trial documents.")
        )
      )
    )
  )
)

# Define Server
server <- function(input, output) {
  
  # Reactive value to store results
  search_results <- reactiveVal(NULL)
  
  observeEvent(input$search_btn, {
    req(input$query)
    
    # Call Python Backend
    # Assuming backend is running on localhost:8000
    url <- "http://127.0.0.1:8000/search"
    
    body <- list(
      text = input$query,
      top_k = input$top_k
    )
    
    tryCatch({
      response <- POST(url, body = body, encode = "json")
      
      if (status_code(response) == 200) {
        data <- content(response, as = "parsed")
        search_results(data$results)
      } else {
        showNotification("Error connecting to backend.", type = "error")
      }
    }, error = function(e) {
      showNotification(paste("Connection error:", e$message), type = "error")
    })
  })
  
  output$results_ui <- renderUI({
    results <- search_results()
    if (is.null(results)) return(p("Enter a query and click Search."))
    if (length(results) == 0) return(p("No results found."))
    
    # Create a list of result cards
    result_list <- lapply(results, function(res) {
      wellPanel(
        h5(paste("Score:", round(res$score, 4))),
        p(res$document)
      )
    })
    
    do.call(tagList, result_list)
  })
  
  output$data_table <- renderTable({
    # Mock data for the table view
    data.frame(
      ID = 1:4,
      Title = c("Clinical trial A", "Clinical trial B", "Clinical trial C", "Study D"),
      Topic = c("Hypertension", "Vaccine Safety", "Cholesterol", "Knee Replacement")
    )
  })
}

# Run the application 
shinyApp(ui = ui, server = server)
