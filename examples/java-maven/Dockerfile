FROM eclipse-temurin:21-jre-alpine
WORKDIR /app

ARG JAR_FILE=target/*.jar
COPY ${JAR_FILE} app.jar

# Compatible with Kubernetes runAsNonRoot and OpenShift arbitrary UIDs (GID 0)
RUN adduser -S -u 10001 -G root appuser \
    && chgrp -R 0 /app \
    && chmod -R g=u /app

USER 10001
EXPOSE 8080

ENTRYPOINT ["java", "-XX:MaxRAMPercentage=75.0", "-jar", "/app/app.jar"]
