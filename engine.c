# include <stdio.h>
# include <stdlib.h>
# include <string.h>

# define FILTER_SIZE 1000000
# define FILE_NAME "filter.db"

unsigned long djb2_hash(char *str){
    unsigned long hash = 5381;

    while (*str != '\0') {
        int ascii_value = (int)*str;
        hash = (hash * 33) + ascii_value;
        str++;
    }
    return hash % FILTER_SIZE;
}
unsigned long sdbm_hash(char *str) {
    unsigned long hash = 0;
    int c;
    while (*str != '\0') {
        int ascii_value = (int)*str;
        hash = ascii_value + (hash << 6) + (hash << 16) - hash;
        str++;
    }
    return hash % 1000;

}

void save_filter(char *bloom_filter) {
    FILE *file = fopen(FILE_NAME, "wb");
    if (file != NULL) {
        fwrite(bloom_filter, sizeof(char), FILTER_SIZE, file);
        fclose(file);
    }
}

void load_filter(char *bloom_filter) {
    FILE *file = fopen(FILE_NAME, "rb");
    if (file != NULL) {
        fread(bloom_filter, sizeof(char), FILTER_SIZE, file);
        fclose(file);
    } else {
        memset(bloom_filter, 0, FILTER_SIZE);
    }
}

int main(int argc, char *argv[]) {
    if (argc < 3) {
        printf("ERROR : Missing argument. \n");
        return 1;
    }
    char *command = argv[1];
    char *url =argv[2];

    char bloom_filter[FILTER_SIZE];
    load_filter(bloom_filter);

    if(strcmp(command, "add") == 0) {
        unsigned long idx1 = djb2_hash(url);
        unsigned long idx2 = sdbm_hash(url);

        bloom_filter[idx1] = 1;
        bloom_filter[idx2] = 1;

        save_filter(bloom_filter);
        printf("ADDED\n");
    }

    else if (strcmp(command, "check") == 0) {
        unsigned long idx1 = djb2_hash(url);
        unsigned long idx2 = sdbm_hash(url);

        if (bloom_filter[idx1] == 0 || bloom_filter[idx2] == 0) {
            printf("SAFE\n");
        } else {
            printf("WARNING SUSPICIOUS\n");
        }
    }
    else{
        printf("ERROR: Unknown command\n");
        return 1;
    }
    return 0;
}


