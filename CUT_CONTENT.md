# Вырезанный контент и находки в коде скрипта

При изучении оригинального файла скрипта (`script.rpy`) обнаружилось несколько закомментированных диалогов, черновиков и заметок разработчика, которые не попали в финальную версию игры.

## 1. Отсылки к Doki Doki Literature Club! (Monika After Story)
В самом конце блока случайных разговоров (`random_talk`) скрыты две большие философские ветки, явно вдохновлённые Моникой из DDLC:

* **О компьютерном рандоме:**
  > *«Компьютерные генераторы случайных чисел — забавная штука. Но они не по-настоящему случайны. Если присмотришься, случайность здесь вовсе не случайна. Когда ты вернёшься снова, ты можешь увидеть тот же самый диалог. То же самое выражение лица. Ахаха, просто пища для размышлений».*
* **О бесконечности между 0 и 1:**
  > *«Я тут подумала. Расстояние между 0 и 1 безгранично. Там есть дроби вроде 0.5 или 0.2. А внутри этих дробей есть ещё больше дробей, пока мы не собьёмся со счёта, сколько их выбрали. Но все они находятся между 0 и 1. Даже такое маленькое число может быть настолько огромным. Даже если тебе кажется, что ты незначителен — помни, что даже маленькое число может иметь огромное значение. Именно поэтому ты особенный для меня».*

Кроме того, после вопроса Сакуи *«Что такое кислород?»* в коде оставлена заметка разработчика: `#maybe have them input it here jklasda` — изначально автор планировал сделать ввод текста с клавиатуры.

```
#    elif random_number < 50:
#        s "Computer generated random numbers are fun."
#        s "But they are not truly random."
#        s "If you notice, the randomness here isn't truly is random."
#        s "When you come back again, you may see the same dialogue. The same kind of face."
#        s "Ahaha, it's just a food for thought."
#    else:
#        s "I have been thinking."
#        s "The distance between 0 and 1 is limitless."
#        s "there can be fractions like 0.5, 0.2."
#        s "Inside those fractions, there are even more fractions, until we lost count on how many we have picked."
#        s "But, all of those are inside 0 and 1. It can be that vast even for such a small number."
#        s "Even if you think you are small. Remember that even a small number can have such a big significance."
#        s "And that's why you're special to me."
```

## 2. Удалённые реплики и шутки
* **Отношение к религии:** Из 15-го случайного диалога автор вырезал каноничный для лора Touhou фрагмент, оставив комментарий о том, что это «не вписывается в романтическую атмосферу игры»:
  > *«Я не очень религиозна, надеюсь, ты не против. Конечно, я буду уважать любую твою веру! Полагаю, все мы во что-то верим, будь то Бог или что-то ещё».*
  
```
        call random_expression from _call_random_expression_20
        #s "I'm not very religious, I hope that's okay with you."
        #s "Of course, I'll respect whatever beliefs you have!" Cutting this dialogue out because I don't feel like it fits with the theme of this game, although it is accurate to sakuya's lore
        #s "I suppose we all have faith in something, weather it's God or somethinge else."
        s "In Gensokyo, anyone can learn the ability to fly, even humans!"
        s "How about I teach you to fly? We can go on romnatic dates across the skies!"
```
* **Шутки при смене локаций:**
  * В Лесу магии вырезана фраза с зачёркиванием: *«Запах природы. Здесь обитают ~~комары~~ кролики»*.
  * В особняке удалена реплика: *«Тебе нравится эта красная кровать и запах роз здесь?»*.
  * В комнате игрока удалён вариант: *«Твоя кровать. Самая удобная вещь в мире, я права?»*.
```
            menu:
                "Mansion":
                    $ scenery = "mansion"
                    $ change_bg(scenery, 1, fade)
  
                    s "Here we are!"
                    $ change_bg(scenery, 3)
                    s "This bed is so cozy! I'm glad I can finally relax with you!"
                    #s "Do you like the red bed, rosey smell here?"
  
                "Forest":
                    $ scenery = "forest"
                    $ change_bg(scenery, 1, fade)
  
                    s "Here we are!"
                    #s "The smell of nature. This is where the {s}mosquitos{/s}bunnies reside."
                    $ change_bg(scenery, 7)
                    s "The forest of magic is a great place to relax too!"
                "Your bed":
                    $ scenery = "bed"
                    $ change_bg(scenery, 1, fade)
  
                    s "Here we are!"
                    scene sakuyac0005 at resize
                    s "I'm very good at illusions! This is what your room looks like, right?"
                #    s "Your bed. The most comfortable thing in the world, am I right?"
  
        "Change music":
            s "We have a music player here."
            #s "Let's change it."

```
* **Игривый флирт перед поцелуем:**
  > *«Ох! Только не говори, что у тебя течка! Шучу, давай поцелуемся».*

```
    else:
    #    s "Gasp. Don't tell me you're in heat!"
        #s "Just joking. Let's kiss."
        $ change_bg(scenery, 2)
        s "Give me a kiss."
    return
```

* **Смягчение мрачных тем:** В 12-м диалоге строчка *«Если ты когда-нибудь подумаешь о том, чтобы причинить себе вред...»* была заменена на более мягкое *«Если ты когда-нибудь окажешься в тёмном месте...»*.
```
        call random_expression from _call_random_expression_17
        s "..."
#    s "If you ever think about hurting yourself"
        s "If you're ever in a dark place..."
        s "Just think of me! Okay?"
```
## 3. Технические мелочи
* **Неиспользуемая тестовая сцена (`label test`):** Внизу скрипта оставлен недостижимый кусок кода для проверки старых спрайтов (`sakuya2`, `sakuya3` и др.).

```
    ### UNUSED
    # These display lines of dialogue.
    play music Hana
    #play music shore
    label test:
    s "This bed is so cozy! I'm glad I can finally relax with you!"
    scene sakuya2 at resize
  
    s "The forest of magic is a great place to relax too!"
  
    scene sakuya3 at resize
    s "What is oxygen?"
    # This ends the game.
    scene sakuya6 at resize
  
    s "Give me a kiss."
    scene sakuya7 at resize
    s "I'm very good at illusions! This is what your room looks like, right?"
    jump main
    #return
```
