## emit benchmark: c2-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-c2-dense-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-c2-dense-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: c2-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-c2-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-c2-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense: MB/s](./ryml-bm-emit-c2-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-c2-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-c2-dense: CPU time](./ryml-bm-emit-c2-dense-cmp-cpu_time_ms.png)](./ryml-bm-emit-c2-dense-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                    emit benchmark: c2-dense                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1202.24 | 170.71x | 16970.72% |          0.55 |       0.01x |     -99.41% |
| ryml.tree         | 1521.16 | 215.99x | 21498.97% |          0.43 |       0.00x |     -99.54% |
| fyaml_str_reserve |   42.71 |   6.06x |   506.49% |         15.43 |       0.16x |     -83.51% |
| fyaml_str         |   42.85 |   6.08x |   508.46% |         15.38 |       0.16x |     -83.56% |
| fyaml_ostream     |   42.86 |   6.09x |   508.54% |         15.37 |       0.16x |     -83.57% |
| yamlcpp_          |    7.04 |   1.00x |     0.00% |         93.56 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

