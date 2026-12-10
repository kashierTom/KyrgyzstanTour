from django.core.management.base import BaseCommand
from modeltranslation.translator import translator

TARGETS = ('ru', 'ky')


def translate(text, target):
    # сюда подключи выбранный сервис (Google, Yandex, LLM) и верни переведённый текст
    raise NotImplementedError


class Command(BaseCommand):
    help = 'Заполняет пустые переводы ru/ky из английского текста'

    def handle(self, *args, **options):
        for model in translator.get_registered_models():
            fields = translator.get_options_for_model(model).fields.keys()
            for obj in model.objects.all():
                changed = False
                for field in fields:
                    source = getattr(obj, f'{field}_en', None)
                    if not source:
                        continue
                    for lang in TARGETS:
                        attr = f'{field}_{lang}'
                        if not getattr(obj, attr):
                            setattr(obj, attr, translate(source, lang))
                            changed = True
                if changed:
                    obj.save()
        self.stdout.write('Готово')