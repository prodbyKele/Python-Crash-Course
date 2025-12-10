favorite_languages = {
    'jen': ['python', 'rust'], 
    'sarah': ['c'],
    'edward': ['rust', 'go'],
    'phil': ['python', 'haskeli'],
    'kele' : ['python'],
    }

# language = favorite_languages['sarah'].title()
# print(f'Sarah\'s favorite language is {language} ')


#LOOPING WITH THE ITEMS() METHOD
# for name, language in favorite_languages.items():
#     print(f'{name.title()}\'s favorite language is {language.title()}')


#LOOPING WITH THE KEYS() METHOD
# for name in favorite_languages.keys():
#     print(f'{name.title()}')

# friends = ['phil', 'sarah']
# for name in favorite_languages.keys():
#     print(f'Hi {name.title()}.')
    
#     if name in friends:
#         language = favorite_languages[name].title()
#         print(f'\t{name.title()}, I see you love {language}!')

# if 'erin' not in favorite_languages.keys():
#     print('Erin, please take our poll!')


#USING THE SORTED() FUNCTION TO PRINT THE KEYS    
# for name in sorted(favorite_languages.keys()):
#     print(f'{name.title()}, thank you for taking the poll.')
    
#LOOPING THROUGH ALL THE VALUES()
# print('The following messages have been mentioned:')
# for language in favorite_languages.values():
#     print(language.title())
    
# #USING A set()
# print('The following messages have been mentioned:')
# for language in set(favorite_languages.values()):
#     print(language.title())


# #Creating a set with braces    
# languages = {'python', 'c', 'python'}
# print(languages) 

#NESTING
for name, language in favorite_languages.items():
    if len(language) > 1:
        print(f'\n{name.title()}\'s favorite languages are:')
        for language in language:
            print(f'\t{language.title()}')
     
    else:
        print(f'\n{name.title()}\'s favorite language is:')
        for language in language:
            print(f'\t{language.title()}')
        