## parse benchmark: cjk-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-cjk-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-cjk-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: cjk-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-cjk-plain-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-cjk-plain-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-plain: MB/s](./ryml-bm-parse-cjk-plain-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-cjk-plain-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-plain: CPU time](./ryml-bm-parse-cjk-plain-cmp-cpu_time_ms.png)](./ryml-bm-parse-cjk-plain-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: cjk-plain                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  326.28 |  27.73x | 2672.98% |          0.96 |       0.04x |     -96.39% |
| ryml.ievt_noresize  |  379.71 |  32.27x | 3127.01% |          0.82 |       0.03x |     -96.90% |
| ryml.tree           |  365.85 |  31.09x | 3009.27% |          0.86 |       0.03x |     -96.78% |
| libyaml_arena       |  126.43 |  10.75x |  974.52% |          2.48 |       0.09x |     -90.69% |
| libyaml_arena_reuse |  130.78 |  11.11x | 1011.43% |          2.39 |       0.09x |     -91.00% |
| libfyaml_arena      |    1.96 |   0.17x |  -83.37% |        159.99 |       6.01x |     501.38% |
| yamlcpp_arena       |   11.77 |   1.00x |    0.00% |         26.60 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

