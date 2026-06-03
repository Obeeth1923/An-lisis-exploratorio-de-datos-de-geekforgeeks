library(ggplot2)
library(dplyr)
library(tidyr)
library(GGally)

set.seed(42)
n <- 200

df <- data.frame(
  edad         = sample(18:65, n, replace = TRUE),
  salario      = rnorm(n, mean = 35000, sd = 10000),
  educacion    = sample(c("Primaria", "Secundaria", "Universidad", "Posgrado"), n, replace = TRUE),
  experiencia  = sample(0:40, n, replace = TRUE),
  satisfaccion = sample(c("Baja", "Media", "Alta"), n, replace = TRUE),
  ventas       = rnorm(n, mean = 5000, sd = 1500)
)

df$salario[sample(1:n, 15)]   <- NA
df$educacion[sample(1:n, 10)] <- NA
df$salario[1] <- 200000
df$salario[2] <- -5000

print(dim(df))
str(df)
print(colSums(is.na(df)))
print(head(df, 5))

df$salario[is.na(df$salario)]     <- median(df$salario, na.rm = TRUE)
df$educacion[is.na(df$educacion)] <- names(sort(table(df$educacion), decreasing = TRUE))[1]

print(summary(df))

par(mfrow = c(2, 3), mar = c(4, 4, 3, 1))
hist(df$edad,       breaks = 20, col = "steelblue", main = "Edad",        xlab = "Edad")
hist(df$salario,    breaks = 20, col = "salmon",    main = "Salario",      xlab = "Salario")
boxplot(df$experiencia, col = "lightgreen",          main = "Experiencia",  ylab = "Años")
barplot(table(df$educacion),    col = "mediumpurple", main = "Educación",   las = 2)
barplot(table(df$satisfaccion), col = "orange",       main = "Satisfacción",las = 2)
hist(df$ventas, breaks = 20, col = "teal",            main = "Ventas",      xlab = "Ventas")

numericas <- df %>% select(edad, salario, experiencia, ventas)
print(round(cor(numericas), 3))

ggplot(df, aes(x = experiencia, y = salario)) +
  geom_point(alpha = 0.5, color = "steelblue") +
  geom_smooth(method = "lm", color = "red") +
  labs(title = "Experiencia vs Salario") +
  theme_minimal()

cor_long <- as.data.frame(as.table(cor(numericas)))
names(cor_long) <- c("Var1", "Var2", "Correlacion")
ggplot(cor_long, aes(x = Var1, y = Var2, fill = Correlacion)) +
  geom_tile(color = "white") +
  geom_text(aes(label = round(Correlacion, 2)), size = 4) +
  scale_fill_gradient2(low = "blue", mid = "white", high = "red", midpoint = 0) +
  labs(title = "Mapa de Correlación") +
  theme_minimal()

pairs(numericas, col = "steelblue", pch = 19, cex = 0.5, main = "Pairplot")

Q1  <- quantile(df$salario, 0.25)
Q3  <- quantile(df$salario, 0.75)
IQR_val <- Q3 - Q1
df_limpio <- df %>% filter(salario >= Q1 - 1.5 * IQR_val, salario <= Q3 + 1.5 * IQR_val)

df_limpio <- df_limpio %>%
  mutate(
    salario_normalizado   = (salario - min(salario)) / (max(salario) - min(salario)),
    salario_estandarizado = (salario - mean(salario)) / sd(salario),
    log_salario           = log1p(salario)
  )

print(head(df_limpio %>% select(salario, salario_normalizado, salario_estandarizado, log_salario), 5))
