package com.example.javaAPI.Controller;

import java.util.List;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.example.javaAPI.Service.ExchangeRateService;
import com.example.javaAPI.dto.ExchangeRateDTO;

import lombok.RequiredArgsConstructor;


@RestController
@RequestMapping("/api")
@RequiredArgsConstructor 
public class ExchangeRateController {
    private final ExchangeRateService exchangeRateService;
    
    @GetMapping("/currency/{currency}")
    public List<ExchangeRateDTO> findByCurrency(@PathVariable String currency) {
        return exchangeRateService.findAllByCurrency(currency);
    }
    
    
}
