package com.ruoyi.teach.controller;

import com.ruoyi.common.core.controller.TeachBaseController;
import com.ruoyi.common.core.domain.AjaxResult;
import com.ruoyi.teach.domain.entity.ResearchProject;
import com.ruoyi.teach.service.IResearchProjectService;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController
@RequiredArgsConstructor
@RequestMapping("/research/projectinfo")
public class ResearchProjectController extends TeachBaseController {

    private final IResearchProjectService researchProjectService;

    @GetMapping("/list")
    public AjaxResult list(
            @RequestParam(value = "PrjName", required = false) String prjName,
            @RequestParam(value = "PrjCode", required = false) String prjCode,
            @RequestParam(value = "Manager", required = false) String manager,
            @RequestParam(value = "Status", required = false) String status,
            @RequestParam(value = "pageNum", required = false) Integer pageNum,
            @RequestParam(value = "pageSize", required = false) Integer pageSize
    ) {
        startPage(pageNum, pageSize);
        return getPagedData(
                researchProjectService.findByConditions(prjName, prjCode, manager, status, pageNum, pageSize),
                pageNum,
                pageSize
        );
    }

    @GetMapping("/{id}")
    public AjaxResult detail(@PathVariable("id") Long id) {
        return success(researchProjectService.findById(id));
    }

    @PostMapping("/create")
    public AjaxResult add(@RequestBody ResearchProject researchProject) {
        return success(researchProjectService.addResearchProject(researchProject));
    }

    @PutMapping("/update/{id}")
    public AjaxResult update(@PathVariable("id") Long id, @RequestBody ResearchProject researchProject) {
        researchProject.setId(id);
        return success(researchProjectService.updateResearchProject(researchProject));
    }

    @DeleteMapping("/delete/{id}")
    public AjaxResult delete(@PathVariable("id") Long id) {
        return success(researchProjectService.deleteResearchProject(id));
    }
}
