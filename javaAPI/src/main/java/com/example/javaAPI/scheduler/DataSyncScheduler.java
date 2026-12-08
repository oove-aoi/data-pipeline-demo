package com.example.javaAPI.scheduler;

import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import lombok.RequiredArgsConstructor;

@Component 
@RequiredArgsConstructor 
public class DataSyncScheduler {
    private final PythonExecutor pythonExecutor;

    @Scheduled (cron = "0 0 8 * * *")
    public void executeExchangeRateSync() {
        pythonExecutor.execute();
    }
}
