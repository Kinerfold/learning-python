history = load_search_history()

        if not history:
            print('История поиска пуста')
            
            return # останавливаем функцию, т.к. при not history, функция продолжвет выполнятся дальше
        
        print(history)
        
        choice = int(input('Номер запроса: '))
        
        if 1 <= choice <= len(history):
            selected = history[choice - 1]
            
            query = selected['query']
            
            search_repositories(query)