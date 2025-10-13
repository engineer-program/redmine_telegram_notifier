from datetime import *
import redminelib
from redminelib.exceptions import ForbiddenError
from decouple import config


class ApiRedmine(redminelib.Redmine):
    def __init__(self, url, username:str=None, password:str=None, key:str=None):
        try:
            if username and password:
                super().__init__(url,
                                 username=username,
                                 password=password)
            if key:
                super().__init__(url,
                                 key=key)
        except ForbiddenError:
            raise('Неверные данные для входа в Redmine')
            
    def get_id_user(self, name):
        users = self.user.filter(name=name)
        if len(users) != 0:
            user = users[0]
            return user.id
        else:
            return None
        
    def get_names_all_users(self):
        list_user_from_redmine = list(map(str, self.user.all()))
        return list(map(lambda x: ' '.join(x.strip().split()[::-1]), list_user_from_redmine))
        
    def get_activity_id(self, activity):
        enumerations = self.enumeration.filter(resource='time_entry_activities')
        for enumeration in enumerations:
            if enumeration.name == activity:
                return enumeration.id
        return None
    
    def get_new_users(self, days_period:int=1) -> list|None:
        users = self.user.filter(status=1)
        if users:
            new_users = filter(lambda x: x.created_on > datetime.now() - timedelta(days=days_period), users)
        else:
            new_users = None
        return new_users

    @staticmethod
    def get_user_info_for_display(user:redminelib.resources.standard.User) -> str:
        custom_fields = {field.name: field.value for field in user.custom_fields}
        result = f'ФИО - {user.lastname.strip().capitalize()} {user.firstname.strip().capitalize()}'
        if custom_fields['Отчество'] != '':
            result += f' {custom_fields["Отчество"].strip()}'
        if custom_fields['Должность'] != '':
            result += f', должность - {custom_fields["Должность"]}'
        if user.mail != '':
            result += f', e-mail - {user.mail}'
        if custom_fields['Дата трудоустройства'] != '':
            result += f', дата трудоустройства - {custom_fields["Дата трудоустройства"]}'
        return result

    def get_new_users_for_notification(self, days_period:int=1) -> str:
        try:
            new_users = self.get_new_users(days_period)
            users_for_notification_list = list(map(lambda x: self.get_user_info_for_display(x), new_users))
            if users_for_notification_list:
                result = f'Новые сотрудники за последний (-ие) {days_period} день (дней) - {len(users_for_notification_list)} человек:\n'
                result += '\n\n'.join(users_for_notification_list)
                return result
            else:
                return f'Новые пользователи за последний(-ие) {days_period} день(дни) отсутствуют'
        except:
            return 'Ошибка подключения к серверу Redmine! Обратитесь к администратору бота.'
       
       
redmine_url = config('HTTP_REDMINE')
redmine_bot = ApiRedmine(redmine_url, key=config('REDMINE_API_KEY'))

if __name__ == '__main__':
    result = redmine_bot.get_new_users_for_notification(days_period=7)
    print(result)

    # get_user_info_for_display(redmine_bot.user.get(167))
    # new_users_for_notification = list(map(, new_users))
