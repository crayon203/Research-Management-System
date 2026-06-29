package com.ruoyi.teach.controller;

import com.ruoyi.common.core.controller.TeachBaseController;
import com.ruoyi.common.core.domain.AjaxResult;
import com.ruoyi.teach.domain.entity.ResearchAchievement;
import com.ruoyi.teach.service.IResearchAchievementService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/research/achievementinfo")
public class ResearchAchievementController extends TeachBaseController {

    private final IResearchAchievementService researchAchievementService;

    @GetMapping("/list")
    public AjaxResult list(
            @RequestParam(value = "AchievementName", required = false) String achievementName,
            @RequestParam(value = "AchievementType", required = false) String achievementType,
            @RequestParam(value = "Level", required = false) String level,
            @RequestParam(value = "Organization", required = false) String organization,
            @RequestParam(value = "Status", required = false) String status,
            @RequestParam(value = "pageNum", required = false) Integer pageNum,
            @RequestParam(value = "pageSize", required = false) Integer pageSize
    ) {
        startPage(pageNum, pageSize);
        return getPagedData(
                researchAchievementService.findByConditions(achievementName, achievementType, level, organization, status, pageNum, pageSize),
                pageNum,
                pageSize
        );
    }

    @GetMapping("/{id}")
    public AjaxResult detail(@PathVariable("id") Long id) {
        return success(researchAchievementService.findById(id));
    }

    @PostMapping("/create")
    public AjaxResult add(@RequestBody ResearchAchievement researchAchievement) {
        return success(researchAchievementService.addResearchAchievement(researchAchievement));
    }

    @PutMapping("/update/{id}")
    public AjaxResult update(@PathVariable("id") Long id, @RequestBody ResearchAchievement researchAchievement) {
        researchAchievement.setId(id);
        return success(researchAchievementService.updateResearchAchievement(researchAchievement));
    }

    @DeleteMapping("/delete/{id}")
    public AjaxResult delete(@PathVariable("id") Long id) {
        return success(researchAchievementService.deleteResearchAchievement(id));
    }
}
