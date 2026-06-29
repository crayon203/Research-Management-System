package com.ruoyi.teach.controller;

import com.ruoyi.common.core.controller.TeachBaseController;
import com.ruoyi.common.core.domain.AjaxResult;
import com.ruoyi.teach.domain.entity.ResearchPaper;
import com.ruoyi.teach.service.IResearchPaperService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/research/paperinfo")
public class ResearchPaperController extends TeachBaseController {

    private final IResearchPaperService researchPaperService;

    @GetMapping("/list")
    public AjaxResult list(
            @RequestParam(value = "Title", required = false) String title,
            @RequestParam(value = "Author", required = false) String author,
            @RequestParam(value = "Journal", required = false) String journal,
            @RequestParam(value = "Type", required = false) String type,
            @RequestParam(value = "Level", required = false) String level,
            @RequestParam(value = "pageNum", required = false) Integer pageNum,
            @RequestParam(value = "pageSize", required = false) Integer pageSize
    ) {
        startPage(pageNum, pageSize);
        return getPagedData(
                researchPaperService.findByConditions(title, author, journal, type, level, pageNum, pageSize),
                pageNum,
                pageSize
        );
    }

    @GetMapping("/{id}")
    public AjaxResult detail(@PathVariable("id") Long id) {
        return success(researchPaperService.findById(id));
    }

    @PostMapping("/create")
    public AjaxResult add(@RequestBody ResearchPaper researchPaper) {
        return success(researchPaperService.addResearchPaper(researchPaper));
    }

    @PutMapping("/update/{id}")
    public AjaxResult update(@PathVariable("id") Long id, @RequestBody ResearchPaper researchPaper) {
        researchPaper.setId(id);
        return success(researchPaperService.updateResearchPaper(researchPaper));
    }

    @DeleteMapping("/delete/{id}")
    public AjaxResult delete(@PathVariable("id") Long id) {
        return success(researchPaperService.deleteResearchPaper(id));
    }
}
