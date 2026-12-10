#include <stdio.h>

struct Student {
    char name[30];
    float promedio;
    void (*saludar)(struct Student¨*);
    void (*despedir)(struct Student*);
};

void saludar_estudiante(struct Student *s) {
    printf("Hola, %s (promedio: %.2f)\n", s->name, s->promedio);
}

void despedir_estudiante(struct Student *s) {
    printf("Adios, %s\n", s->name);
}

int main(void) {
    struct Student s1 = {
        "Leonardo",
        9.5,
        saludar_estudiante,
        despedir_estudiante
    };

    s1.saludar(&s1);
    s1.despedir(&s1);

    return 0;
}